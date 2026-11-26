# Informe de pruebas — Roomies San Carlos (RoomSearch)

**Universidad Técnica Nacional · Ingeniería en Software · ISW-622 Pruebas de Software**  
**Grupo:** SC02 · **Profesor:** Andrés Joseph Jiménez Leandro  
**Versión:** 1.1 · **Ciclo ejecutado:** 25–26 de noviembre de 2026 · **Corte de resultados:** 26 de noviembre de 2026  
**Base del producto:** `RoomSearch/main` en commit `3bbcb036b9f1211a4b2ae61f2261c3435ef7a0b9` · **Correcciones del ciclo:** segundo commit de este repositorio de QA.

## Tabla de contenidos

1. Datos generales y equipo
2. Introducción
3. Resultados: unitarias, funcionales, regresión, seguridad, usabilidad y automatización
4. Evaluación del ciclo
5. Recomendaciones
6. Anexos y evidencia

## 1. Datos generales y equipo

**Proyecto:** Roomies San Carlos (repositorio RoomSearch). **Grupo:** SC02. **Objetivo del sistema:** descubrir y publicar viviendas compartidas en San Carlos mediante búsqueda geográfica, gestión de anuncios y moderación. El producto continúa en desarrollo.

| Nombre | Rol | Correo UTN | Teléfono |
|---|---|---|---|
| Jefry Sebastián Hernández González | Coordinador | jesehernandezgo@est.utn.ac.cr | Reservado para entrega UTN |
| Laura Martínez Pérez | Integrante | lamartinezpe@est.utn.ac.cr | Reservado para entrega UTN |

## 2. Introducción

Se ejecutó, antes del plazo máximo de tres días, un ciclo de QA basado en riesgo sobre una copia local del código. Se fijó el commit, se levantó MySQL 8.4 con datos semilla, se instalaron dependencias desde los lockfiles y se ejecutaron suites existentes y un recorrido independiente de API/navegador. Se registraron defectos, se aplicaron dos correcciones locales de interfaz y se repitieron los casos afectados y la suite de frontend. Las pruebas se hicieron en Windows 11, PHP 8.4.23, Node 26.7.0 y Chrome 158.

El alcance y criterios están en el plan. El resultado de QA describe esta versión y este entorno; no equivale a una certificación de seguridad ni a una aprobación de despliegue.

## 3. Resultados

### 3.1 Pruebas unitarias

La suite de módulos de dominio pasó **37/37** pruebas unitarias: 30 de propiedades (652 aserciones) y 7 de roles/identidad (15 aserciones). Validan ubicaciones, enums y reglas de rol. La suite completa de backend, que además incluye pruebas de integración y API contra MySQL real, pasó **292/292 pruebas y 1576 aserciones** en 58,471 s en la corrida final registrada. Esto satisface el umbral de 100 % para las pruebas ejecutadas. Las salidas de la suite completa y de las dos subseries unitarias se adjuntan en `evidencia/phpunit_*.txt`.

### 3.2 Pruebas funcionales

El recorrido propio final aprobó **10/10 casos**. Cuatro casos de API comprobaron listado (19 datos), filtro de apartamentos (7 resultados), rechazo de rango invertido (HTTP 422) y búsqueda a 1 km (4 resultados). Dos casos verificaron acceso sin token (401) y restricción de moderación a inquilino autenticado (403). Cuatro casos de UI comprobaron mapa móvil sin desbordamiento, lista y ficha de inmueble, formulario de ingreso y ausencia de texto técnico. El resultado se guarda en `evidencia/resultados_e2e.json`.

Durante la primera ejecución funcional, **UI-02** falló porque la ficha quedaba en blanco y **UI-04** falló por un comentario de código visible en el ingreso. Se registraron como DEF-01 y DEF-02. En la copia local se movió el hook de React antes de los retornos condicionales y se convirtió el texto en un comentario JSX; ambos casos pasaron después. La solicitud de integrar esas correcciones en el proyecto original queda pendiente de su equipo; no se afirma haber recibido una respuesta externa.

### 3.3 Pruebas de regresión

Tras las dos correcciones, el recorrido completo pasó **10/10** y la suite Vitest pasó **365/365 pruebas en 21 archivos**. TypeScript, ESLint, Prettier y el build de Vite también terminaron sin errores. El log de Vitest está en `evidencia/vitest_regresion.txt`.

La primera corrida de Vitest con el límite por defecto de 5 s terminó en 359/365: la primera prueba axe agotó tiempo y cinco posteriores encontraron axe todavía ocupado. La repetición aislada de accesibilidad con 15 s pasó 16/16; la suite completa con ese límite pasó 365/365, tanto antes como después de las correcciones. Se clasifica como sensibilidad del arnés en este equipo, no como seis fallos de accesibilidad del producto. No se modificaron aserciones para obtener el resultado.

### 3.4 Pruebas de seguridad

Los controles de acceso del recorrido pasaron: **SEG-01** devolvió 401 y **SEG-02** devolvió 403. La validación de rango inválido devolvió 422. Las suites del backend incluyen pruebas adicionales de autenticación, roles y rate limiting, aunque este ciclo no equivale a una prueba de penetración.

La auditoría de dependencias dejó un riesgo abierto: `composer audit --no-dev` identificó **9 avisos en 6 paquetes de producción**; la mayoría no tenía severidad clasificada en el reporte. `npm audit --omit=dev` informó **1 aviso alto en Vite**, herramienta del frontend. Los JSON completos están en `evidencia/composer_audit.json` y `evidencia/npm_audit.json`. No se determinó si cada aviso es explotable en esta configuración. El criterio de seguridad para liberar no se considera cumplido hasta revisar, actualizar o justificar los avisos (DEF-03). HTTPS y CSP de producción no pudieron verificarse porque el repositorio no dispone aún de servidor web de producción.

### 3.5 Pruebas de usabilidad y accesibilidad

Se aplicó una **revisión heurística instrumentada**, sin participantes externos. Tres tareas del recorrido fueron observables y terminaron: ver resultados en mapa móvil, abrir la ficha desde la lista y localizar el formulario de ingreso (**3/3 después de corrección**). A 390 × 844 no hubo desbordamiento horizontal. Las pruebas automatizadas de accesibilidad del frontend pasaron **16/16** con el límite de tiempo ajustado. La comparación visual confirmó una ficha legible y una barra de acciones visible en móvil.

Indicadores: finalización de tareas instrumentadas 100 %; desbordamientos horizontales 0; fallos axe en el conjunto ejecutado 0. Estos indicadores no sustituyen una prueba con personas usuarias ni cubren contraste real de todos los estados en un navegador. El comentario técnico visible de DEF-02 afectaba la claridad de la pantalla de ingreso y fue retirado.

### 3.6 Pruebas automatizadas obligatorias

La entrega incluye tres niveles reproducibles: **PHPUnit** (292 pruebas del backend, de ellas 37 unitarias de dominio), **Vitest** (365 pruebas del frontend, incluidas 16 de accesibilidad) y el script propio `qa/scripts/test_recorrido.py` (10 casos de API e interfaz ejecutados en Chrome). Los scripts y resultados finales se adjuntan; las pruebas manuales o inspecciones del código no se sumaron artificialmente a estos conteos.

## 4. Evaluación del ciclo

| Tipo | Umbral del plan | Resultado | Decisión |
|---|---|---|---|
| Unitarias | 100 % | 37/37 de dominio; backend completo 292/292 | Cumple |
| Funcionales | ≥ 90 % y críticos 100 % | 10/10 finales; dos defectos iniciales corregidos localmente | Cumple en la copia QA |
| Regresión | 100 % de casos corregidos y suite afectada | UI-02/UI-04 y 365/365 Vitest | Cumple |
| Seguridad | Accesos 100 % y sin avisos altos/críticos sin tratamiento | Accesos 2/2; avisos de dependencias abiertos | No cumple para liberación |
| Usabilidad | ≥ 80 % tareas, 0 desbordamientos, 0 fallos axe | 3/3 instrumentadas; 0 desbordamientos; 16/16 axe | Cumple en el alcance medido |

**Decisión conjunta propuesta para el grupo SC02:** cerrar este ciclo de QA **con pendientes** y conservar la copia corregida para defensa. La versión no debe declararse lista para producción hasta tratar DEF-03, verificar los controles del servidor de producción y actualizar la documentación. El README actual contradice funciones y conteos observados (DEF-04). La ausencia de pruebas con usuarios reales y de evaluación de carga es una limitación explícita.

## 5. Recomendaciones

1. Integrar las correcciones locales DEF-01 y DEF-02 mediante revisión de código y mantener el recorrido móvil lista–detalle como prueba de regresión.
2. Priorizar actualización de dependencias a versiones corregidas; volver a ejecutar auditorías, backend, frontend y recorrido tras cada cambio.
3. Actualizar el README para que describa la versión real, sus funciones pendientes y los conteos vigentes de pruebas.
4. Antes de liberar, disponer servidor de producción y verificar HTTPS, CSP y cabeceras de seguridad en ese entorno.
5. Realizar una sesión breve con usuarios objetivo para medir tiempo, errores y satisfacción en búsqueda y contacto; la revisión instrumentada actual no da esos datos.

## 6. Anexos y evidencia

- `casos_prueba.md`: fichas con código, entorno, pasos, esperado, obtenido, prioridad y estado.
- `defectos.md`: cuatro registros con el formato solicitado y solicitudes de corrección.
- `listas_chequeo.md`: control de entorno, ejecución y cierre.
- `evidencia/resultados_e2e.json`: 10 resultados finales del recorrido automatizado.
- `evidencia/phpunit_completo.txt`, `phpunit_propiedades_unit.txt` y `phpunit_identidad_unit.txt`: resultados de backend y dominio.
- `evidencia/vitest_regresion.txt`: 21 archivos y 365 pruebas aprobadas.
- `evidencia/composer_audit.json` y `evidencia/npm_audit.json`: avisos de dependencias.
- `evidencia/01_busqueda_movil.png`, `02_lista_movil.png`, `03_detalle_movil.png`, `04_ingreso_desktop.png`: capturas de verificación.
- `scripts/ejecutar_recorrido.py` y `scripts/test_recorrido.py`: scripts reproducibles. Requieren PHP, Node, dependencias instaladas, MySQL y Chrome local.

**Comandos de reproducción:** en `backend`, `php artisan test --compact`; en `frontend`, `npm run test -- --testTimeout 15000`, `npm run typecheck`, `npm run lint`, `npm run format:check` y `npm run build`; en raíz, `python qa/scripts/ejecutar_recorrido.py` tras instalar dependencias y sembrar la base. Los scripts de navegador usan cuentas semilla documentadas y no guardan el token en archivos.
