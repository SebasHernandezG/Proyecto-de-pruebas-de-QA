# Verificar el ciclo de QA por cuenta propia

Estas instrucciones se ejecutan desde la raíz de este repositorio en PowerShell. La evidencia histórica del 25–26 de noviembre está en `qa/evidencia/`; repetir las órdenes genera resultados nuevos y permite contrastarlos. La base debe tener los 19 inmuebles semilla. Usa PHP 8.4, Composer, Node 20+, Docker, Python 3 y Google Chrome. Para el recorrido propio instala `playwright` de Python (`python -m pip install playwright`). En esta computadora esas herramientas ya estaban disponibles durante el ciclo.

## 1. Preparar el proyecto una vez

```powershell
docker compose up -d mysql
docker compose exec -T mysql mysql -uroot -proot -e "CREATE DATABASE IF NOT EXISTS roomies_testing; GRANT ALL PRIVILEGES ON roomies_testing.* TO 'roomies'@'%';"
cd backend
composer install
Copy-Item .env.example .env
php artisan key:generate
php artisan migrate --seed
cd ..\frontend
npm ci
cd ..
```

Si `backend/.env` ya existe, omite `Copy-Item` y `key:generate`; no sobrescribas una configuración en uso. `migrate --seed` prepara la base de desarrollo `roomies`. El archivo `.env` y las dependencias instaladas no se publican en Git.

**En esta computadora**, la copia anterior de RoomSearch ya tiene un contenedor MySQL con los 19 datos semilla en el puerto 3308. Si `docker compose up -d mysql` informa que el puerto está ocupado por `roomsearch-qa-mysql-1`, deja ese contenedor encendido y omite tanto la orden `docker compose exec ...` como `php artisan migrate --seed`: las dos bases ya están preparadas. Las demás órdenes se ejecutan igual desde este repositorio. En una computadora nueva, sigue el bloque completo.

## 2. Repetir las pruebas automáticas

```powershell
cd backend
php artisan test --compact
cd ..\frontend
npm run test -- --testTimeout 15000
cd ..
python qa\scripts\ejecutar_recorrido.py
```

La última orden inicia temporalmente Laravel y Vite, corre 10 comprobaciones en Chrome, imprime `RESUMEN: 10/10 aprobados`, guarda `qa/evidencia/resultados_e2e.json` y cuatro capturas, y detiene los servidores. El resultado puede variar si cambian código, datos o dependencias; un fallo también queda escrito en el JSON. En la corrida documentada pasaron 292 pruebas de backend, 365 de frontend y 10 del recorrido. La suite de frontend usa 15 s por prueba por el tiempo que necesitó axe en este equipo.

## 3. Comprobar tres flujos personalmente en el navegador

Deja abierto un PowerShell para el backend:

```powershell
cd backend
php artisan serve --host=127.0.0.1 --port=8001
```

Abre otro PowerShell para el frontend:

```powershell
cd frontend
npm run dev -- --host 127.0.0.1 --port 5173
```

En Chrome visita `http://127.0.0.1:5173/` y comprueba:

1. **Mapa y resultados:** debe aparecer el mapa de San Carlos con inmuebles. Cambia a la pestaña **Lista**; deben aparecer tarjetas. Si está vacío, revisa que `php artisan migrate --seed` haya terminado y que la API responda en `http://127.0.0.1:8001/api/properties`.
2. **Ficha:** desde **Lista**, abre la primera tarjeta. Debe verse una ficha con datos del inmueble. Antes de DEF-01 esta ruta quedaba en blanco. Anota la URL y si cargó.
3. **Ingreso:** visita `http://127.0.0.1:5173/entrar`. Debe verse el formulario y no debe aparecer el texto técnico `/* * El logo va decorativo`. Antes de DEF-02 ese comentario se veía en pantalla.

Para comprobar API sin interfaz, abre `http://127.0.0.1:8001/api/properties` (debe devolver JSON) y ejecuta:

```powershell
curl.exe -i http://127.0.0.1:8001/api/my/properties
```

Esta última llamada debe devolver HTTP 401 sin token. No publiques credenciales ni datos reales en las capturas. Detén los dos servidores con `Ctrl+C`.

## 4. Registrar lo observado

Anota fecha, sistema, navegador, pasos, resultado esperado y resultado obtenido. Si algo falla, conserva captura, URL y texto del error. Usa el catálogo `qa/casos_prueba.md` y el registro `qa/defectos.md` para comparar con el ciclo anterior. La revisión manual de Laura se documentará como una ejecución nueva, sin atribuirle automáticamente los resultados de esta guía.
