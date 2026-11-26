import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[2]
evidence = root / 'qa' / 'evidencia'
evidence.mkdir(parents=True, exist_ok=True)
flags = subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
processes = []
logs = []

def start(command, cwd, log_name):
    log = (evidence / log_name).open('wb')
    logs.append(log)
    process = subprocess.Popen(command, cwd=cwd, stdout=log, stderr=subprocess.STDOUT, creationflags=flags)
    processes.append(process)
    return process

def ready(url, process):
    for _ in range(60):
        if process.poll() is not None:
            raise RuntimeError(f'Servidor terminó con código {process.returncode}: {url}')
        try:
            urllib.request.urlopen(url, timeout=1).close()
            return
        except Exception:
            time.sleep(0.5)
    raise TimeoutError(f'Servidor no respondió: {url}')

try:
    php = shutil.which('php') or str(Path.home() / '.config' / 'herd' / 'bin' / 'php84' / 'php.exe')
    backend = start([php, '-S', '127.0.0.1:8001', '-t', 'public', 'public/index.php'], root / 'backend', 'servidor_backend.log')
    frontend = start(['node', 'node_modules/vite/bin/vite.js', '--host', '127.0.0.1', '--port', '5173'], root / 'frontend', 'servidor_frontend.log')
    ready('http://127.0.0.1:8001/api/properties', backend)
    ready('http://127.0.0.1:5173/', frontend)
    result = subprocess.run([sys.executable, 'qa/scripts/test_recorrido.py'], cwd=root, encoding='utf-8', errors='replace')
    sys.exit(result.returncode)
finally:
    for process in reversed(processes):
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    for log in logs:
        log.close()
