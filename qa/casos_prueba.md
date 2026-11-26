# Casos de prueba ejecutados — RoomSearch

**Versión:** `3bbcb036b9f1211a4b2ae61f2261c3435ef7a0b9` + correcciones locales de QA. **Fecha:** 25 de noviembre de 2026. **Encargado de ejecución:** equipo SC02 con automatización asistida.

## Ambiente común (campos del machote)

| Campo | Valor |
|---|---|
| Hardware y software | Intel Core i5-12450H, 15,7 GB RAM; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Laravel/PHPUnit, Vitest, Chrome/Playwright |
| Sistema operativo | Windows 11 Home Single Language, versión 10.0.26300 |
| Navegador | Google Chrome 158.0.8127.37 en casos UI; no aplica a API/seguridad de endpoint |
| Resolución | UI móvil 390 × 844; ingreso de escritorio 1366 × 768; no aplica a API |
| Comentarios | Datos semilla: tres cuentas y 19 inmuebles activos. Se usa MySQL real, no SQLite. Resultados finales tras las dos correcciones de interfaz. |

## API-01 — Listado público

**Código:** API-01. **Nombre:** Listado público. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** consultar inmuebles sin iniciar sesión. **Prioridad:** alta. **Precondiciones:** base `roomies` sembrada y API activa. **Pasos:** 1) enviar `GET /api/properties` con `Accept: application/json`; 2) revisar código y arreglo `data`. **Resultado esperado:** HTTP 200 y lista no vacía. **Resultado obtenido:** HTTP 200, 19 inmuebles. **Éxito/fracaso:** éxito. **Notas:** evidencia en `evidencia/resultados_e2e.json`.

## API-02 — Filtro por tipo

**Código:** API-02. **Nombre:** Filtro por tipo. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** limitar el listado a apartamentos. **Prioridad:** alta. **Precondiciones:** datos semilla. **Pasos:** 1) enviar `GET /api/properties?type=apartamento`; 2) comprobar todos los campos `type`. **Resultado esperado:** HTTP 200, resultados no vacíos y todos `apartamento`. **Resultado obtenido:** 7 apartamentos. **Éxito/fracaso:** éxito. **Notas:** sin observaciones adicionales.

## API-03 — Rango de precio inválido

**Código:** API-03. **Nombre:** Rango de precio inválido. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** validar límite inferior mayor al superior. **Prioridad:** alta. **Precondiciones:** API activa. **Pasos:** enviar `GET /api/properties?min_rent=400000&max_rent=200000`. **Resultado esperado:** HTTP 422 con error asociado a `max_rent`. **Resultado obtenido:** HTTP 422 y error en `max_rent`. **Éxito/fracaso:** éxito. **Notas:** sin observaciones adicionales.

## API-04 — Búsqueda por radio

**Código:** API-04. **Nombre:** Búsqueda por radio. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** buscar en 1 km alrededor de Ciudad Quesada. **Prioridad:** crítica. **Precondiciones:** MySQL 8.4 y datos semilla. **Pasos:** enviar `GET /api/properties?lat=10.3236&lng=-84.4274&radius=1000&sort=distance`; revisar `data`. **Resultado esperado:** HTTP 200 y al menos un inmueble dentro del radio. **Resultado obtenido:** 4 inmuebles. **Éxito/fracaso:** éxito. **Notas:** sin observaciones adicionales.

## SEG-01 — Acceso sin token

**Código:** SEG-01. **Nombre:** Acceso sin token. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** impedir lectura de publicaciones propias a visitantes. **Prioridad:** crítica. **Precondiciones:** API activa, ninguna cabecera `Authorization`. **Pasos:** enviar `GET /api/my/properties`. **Resultado esperado:** HTTP 401. **Resultado obtenido:** HTTP 401. **Éxito/fracaso:** éxito. **Notas:** sin observaciones adicionales.

## SEG-02 — Autorización de moderación

**Código:** SEG-02. **Nombre:** Autorización de moderación. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** impedir que una cuenta `tenant` lea la cola administrativa. **Prioridad:** crítica. **Precondiciones:** cuenta semilla `tenant@roomies.test`. **Pasos:** 1) iniciar sesión por API; 2) enviar `GET /api/admin/properties` con el token. **Resultado esperado:** HTTP 403. **Resultado obtenido:** HTTP 403. **Éxito/fracaso:** éxito. **Notas:** el token no se conserva en la evidencia.

## UI-01 — Búsqueda móvil

**Código:** UI-01. **Nombre:** Búsqueda móvil. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** Google Chrome 158.0.8127.37. **Resolución:** 390 × 844. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** abrir mapa en 390 × 844 sin desbordamiento horizontal. **Prioridad:** alta. **Precondiciones:** frontend, API y MySQL activos. **Pasos:** 1) abrir `/`; 2) esperar carga; 3) verificar pestaña “Mapa”; 4) medir `scrollWidth` frente a ancho de ventana. **Resultado esperado:** mapa visible, sin desbordamiento. **Resultado obtenido:** cumple. **Éxito/fracaso:** éxito. **Notas:** `evidencia/01_busqueda_movil.png`.

## UI-02 — Lista y detalle

**Código:** UI-02. **Nombre:** Lista y detalle. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** Google Chrome 158.0.8127.37. **Resolución:** 390 × 844. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** navegar desde resultados móviles a la ficha de un inmueble. **Prioridad:** crítica. **Precondiciones:** zona inicial con cuatro inmuebles. **Pasos:** 1) abrir `/`; 2) seleccionar “Lista”; 3) abrir la primera tarjeta; 4) esperar ficha. **Resultado esperado:** cuatro tarjetas y ficha con título, precio y descripción. **Resultado inicial:** pantalla en blanco por hook condicional de React. **Resultado obtenido tras corrección:** cuatro tarjetas y ficha visible en `/inmuebles/ciudad-quesada/1`. **Éxito/fracaso:** fracaso inicial, éxito en regresión. **Notas:** defecto DEF-01; `evidencia/02_lista_movil.png` y `evidencia/03_detalle_movil.png`.

## UI-03 — Pantalla de ingreso

**Código:** UI-03. **Nombre:** Pantalla de ingreso. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** Google Chrome 158.0.8127.37. **Resolución:** 1366 × 768. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** acceder al formulario desde la ruta de ingreso. **Prioridad:** alta. **Precondiciones:** frontend activo. **Pasos:** abrir `/entrar` a 1366 × 768 y verificar formulario. **Resultado esperado:** formulario con campos de correo y contraseña. **Resultado obtenido:** formulario visible. **Éxito/fracaso:** éxito. **Notas:** `evidencia/04_ingreso_desktop.png`.

## UI-04 — Texto de ingreso

**Código:** UI-04. **Nombre:** Texto de ingreso. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** Google Chrome 158.0.8127.37. **Resolución:** 1366 × 768. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** impedir que un comentario de código aparezca en pantalla. **Prioridad:** media. **Precondiciones:** ruta `/entrar`. **Pasos:** revisar el texto visible sobre el formulario. **Resultado esperado:** solo contenido destinado al usuario. **Resultado inicial:** comentario JSX visible encima del logo. **Resultado obtenido tras corrección:** no aparece comentario técnico. **Éxito/fracaso:** fracaso inicial, éxito en regresión. **Notas:** defecto DEF-02.

## REG-01 — Suite de regresión del frontend

**Código:** REG-01. **Nombre:** Suite de regresión del frontend. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** detectar efectos colaterales de las correcciones de UI-02 y UI-04. **Prioridad:** alta. **Precondiciones:** cambios locales aplicados. **Pasos:** ejecutar `npm run test -- --testTimeout 15000`. **Resultado esperado:** 365 pruebas aprobadas. **Resultado obtenido:** 21 archivos y 365 pruebas aprobados. **Éxito/fracaso:** éxito. **Notas:** `evidencia/vitest_regresion.txt`; el límite de 15 s resuelve el timeout de axe observado en esta máquina sin modificar aserciones.

## SEG-03 — Auditoría de dependencias

**Código:** SEG-03. **Nombre:** Auditoría de dependencias. **Hardware y software:** Intel i5-12450H, 15,7 GB; PHP 8.4.23, MySQL 8.4, Node 26.7.0, Playwright/Vitest según el caso. **Sistema operativo:** Windows 11 Home Single Language. **Navegador:** No aplica (API, auditoría o runner de pruebas). **Resolución:** No aplica. **Comentarios:** ejecución en copia local con datos semilla. **Encargado:** equipo SC02 (ejecución automatizada asistida).

**Descripción:** identificar avisos publicados de los paquetes instalados. **Prioridad:** alta. **Precondiciones:** dependencias instaladas desde lockfiles. **Pasos:** ejecutar `composer audit --no-dev --format=json` y `npm audit --omit=dev --json`. **Resultado esperado para liberación:** ningún aviso alto/crítico sin tratamiento. **Resultado obtenido:** 9 avisos en 6 paquetes de PHP de producción; npm marca 1 aviso alto en Vite. **Éxito/fracaso:** no cumple criterio de liberación. **Notas:** hallazgo DEF-03; la auditoría no demuestra explotación de la aplicación. Evidencia JSON en `evidencia/`.
