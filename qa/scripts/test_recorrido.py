import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
OUT = Path('qa/evidencia')
OUT.mkdir(parents=True, exist_ok=True)
results = []

def check(code, description, action):
    try:
        detail = action()
        results.append({'codigo': code, 'descripcion': description, 'resultado': 'APROBADO', 'detalle': detail})
        print(f'APROBADO {code}: {detail}')
    except Exception as exc:
        results.append({'codigo': code, 'descripcion': description, 'resultado': 'FALLIDO', 'detalle': str(exc)})
        print(f'FALLIDO {code}: {exc}')

with sync_playwright() as p:
    browser = p.chromium.launch(channel='chrome', headless=True)
    request = p.request.new_context(base_url='http://127.0.0.1:8001', extra_http_headers={'Accept': 'application/json'})

    def api_publica():
        response = request.get('/api/properties')
        assert response.status == 200, response.status
        data = response.json()['data']
        assert data, 'El listado vino vacío con datos semilla'
        return f'HTTP 200; {len(data)} inmuebles en la página'
    check('API-01', 'Listado público de inmuebles', api_publica)

    def api_filtro():
        response = request.get('/api/properties?type=apartamento')
        assert response.status == 200, response.status
        data = response.json()['data']
        assert data and all(item['type'] == 'apartamento' for item in data), data
        return f'HTTP 200; {len(data)} resultados, todos apartamento'
    check('API-02', 'Filtro por tipo de inmueble', api_filtro)

    def api_validacion():
        response = request.get('/api/properties?min_rent=400000&max_rent=200000')
        assert response.status == 422, response.status
        assert 'max_rent' in response.json().get('errors', {}), response.text()
        return 'HTTP 422 con error en max_rent'
    check('API-03', 'Rechazo de rango de precio invertido', api_validacion)

    def api_radio():
        response = request.get('/api/properties?lat=10.3236&lng=-84.4274&radius=1000&sort=distance')
        assert response.status == 200, (response.status, response.text())
        data = response.json()['data']
        assert data, 'Sin inmuebles en la zona inicial con 19 datos semilla'
        return f'HTTP 200; {len(data)} inmuebles en radio de 1 km'
    check('API-04', 'Búsqueda por radio en zona inicial', api_radio)

    def api_sin_token():
        response = request.get('/api/my/properties')
        assert response.status == 401, response.status
        return 'HTTP 401 sin token'
    check('SEG-01', 'Protección de publicaciones propias', api_sin_token)

    def api_rol():
        login = request.post('/api/login', data={'email': 'tenant@roomies.test', 'password': 'password'})
        assert login.status == 200, (login.status, login.text())
        token = login.json()['token']
        response = request.get('/api/admin/properties', headers={'Authorization': f'Bearer {token}'})
        assert response.status == 403, (response.status, response.text())
        return 'Inquilino autenticado recibe HTTP 403 en moderación'
    check('SEG-02', 'Autorización por rol en moderación', api_rol)
    request.dispose()

    page = browser.new_page(viewport={'width': 390, 'height': 844})
    network = []
    page.on('response', lambda response: network.append({'url': response.url, 'status': response.status}) if '/api/' in response.url else None)
    page.on('requestfailed', lambda request: network.append({'url': request.url, 'error': request.failure}) if '/api/' in request.url else None)
    def ui_movil():
        page.goto('http://127.0.0.1:5173/', wait_until='networkidle')
        assert page.get_by_role('tab', name='Mapa').is_visible()
        assert not page.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        page.screenshot(path=str(OUT / '01_busqueda_movil.png'))
        return 'Mapa visible; sin desbordamiento horizontal a 390 px'
    check('UI-01', 'Búsqueda en móvil', ui_movil)

    def ui_lista_detalle():
        page.get_by_role('tab', name='Lista').click()
        cards = page.locator('article')
        cards.first.wait_for(state='visible', timeout=10000)
        count = cards.count()
        assert count >= 1, 'No hay tarjetas en lista'
        page.screenshot(path=str(OUT / '02_lista_movil.png'))
        cards.first.locator('a[aria-label^="Ver "]').click()
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(2000)
        assert re.search(r'/inmuebles/.+/\d+$', page.url), page.url
        page.screenshot(path=str(OUT / '03_detalle_despues_click.png'))
        detail_body = page.locator('body').inner_text()[:300]
        assert page.locator('main').is_visible(), f'Detalle no visible. URL: {page.url}. Texto: {detail_body}'
        page.screenshot(path=str(OUT / '03_detalle_movil.png'))
        return f'{count} tarjetas; detalle abierto en {page.url}'
    check('UI-02', 'Lista y detalle de inmueble', ui_lista_detalle)
    (OUT / 'red_ui.json').write_text(json.dumps(network, ensure_ascii=False, indent=2), encoding='utf-8')
    page.close()

    login = browser.new_page(viewport={'width': 1366, 'height': 768})
    def ui_ingreso():
        login.goto('http://127.0.0.1:5173/entrar', wait_until='domcontentloaded')
        login.screenshot(path=str(OUT / '04_ingreso_desktop.png'))
        assert login.get_by_role('form').is_visible()
        return 'Formulario de ingreso visible'
    check('UI-03', 'Pantalla de ingreso', ui_ingreso)

    def ui_comentario():
        assert login.get_by_role('form').is_visible(), 'Pantalla de ingreso no disponible'
        body = login.locator('body').inner_text()
        assert '/* * El logo va decorativo' not in body, 'Comentario de código visible en la interfaz'
        return 'No hay texto técnico visible'
    check('UI-04', 'Texto de interfaz sin comentario técnico', ui_comentario)
    login.close()
    browser.close()

report = {'fecha_utc': datetime.now(timezone.utc).isoformat(), 'navegador': 'Google Chrome (Playwright)', 'casos': results}
(OUT / 'resultados_e2e.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(f"RESUMEN: {sum(x['resultado']=='APROBADO' for x in results)}/{len(results)} aprobados")







sys.exit(1 if any(x['resultado'] == 'FALLIDO' for x in results) else 0)
