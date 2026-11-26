# Registro de defectos y solicitudes de corrección

**Proyecto:** Roomies San Carlos · **Grupo:** SC02 · **Ciclo:** 25–26 de noviembre de 2026. Los resultados se obtuvieron a partir del commit original `3bbcb036b9f1211a4b2ae61f2261c3435ef7a0b9`. Las correcciones DEF-01 y DEF-02 constan en el segundo commit de este repositorio de QA; no están integradas al repositorio original.

## DEF-01 — La ficha de inmueble queda en blanco

| Campo del machote | Registro |
|---|---|
| Código | DEF-01 |
| Hardware y software | Intel i5-12450H, 15,7 GB; React/Vite, Laravel/MySQL, Chrome 158 |
| Sistema operativo | Windows 11 Home Single Language |
| Navegador | Google Chrome 158.0.8127.37 |
| Resolución | 390 × 844 |
| Comentarios | Detectado por UI-02 al abrir la primera tarjeta de la lista móvil |
| Nombre | Ficha completamente en blanco |
| Descripción | La ruta `/inmuebles/ciudad-quesada/1` se abre, pero no dibuja contenido; `PantallaDetalle` llama `useState` después de retornos condicionales, alterando el orden de hooks de React. |
| Encargado | Equipo SC02, corrección local asistida |
| Precondiciones | Base sembrada; frontend y API activos; cuatro inmuebles en zona inicial |
| Pasos | Abrir `/`, cambiar a “Lista”, abrir el primer inmueble y esperar la ficha |
| Resultado esperado | Ficha visible con título, precio, datos y descripción |
| Resultado obtenido | Pantalla vacía en el primer recorrido; tras mover el hook al inicio del componente, ficha visible |
| Prioridad | Crítica |
| Severidad | Alta: bloquea el flujo principal de consulta |
| Notas | Corrección local en `frontend/src/components/detalle/PantallaDetalle.tsx`; regresión UI-02 y 365 pruebas Vitest aprobadas. |

**Solicitud de corrección:** mantener todos los hooks antes de cualquier retorno condicional y añadir el recorrido lista–detalle al control continuo. **Estado:** corregido en copia local, pendiente de integrar por el proyecto original.

## DEF-02 — Comentario técnico visible en la pantalla de ingreso

| Campo del machote | Registro |
|---|---|
| Código | DEF-02 |
| Hardware y software | Intel i5-12450H, 15,7 GB; React/Vite, Chrome 158 |
| Sistema operativo | Windows 11 Home Single Language |
| Navegador | Google Chrome 158.0.8127.37 |
| Resolución | 1366 × 768 |
| Comentarios | Detectado por UI-04 y confirmado visualmente |
| Nombre | Comentario JSX renderizado como texto |
| Descripción | Un comentario escrito como texto entre etiquetas JSX aparece arriba del logo y ocupa varias líneas. |
| Encargado | Equipo SC02, corrección local asistida |
| Precondiciones | Frontend activo |
| Pasos | Abrir `/entrar` y leer el encabezado |
| Resultado esperado | Encabezado con logo y texto destinado al usuario |
| Resultado obtenido | Se mostró texto técnico; tras convertirlo a comentario JSX correcto, dejó de verse |
| Prioridad | Media |
| Severidad | Baja: afecta presentación y confianza, sin bloquear el formulario |
| Notas | Corrección local en `frontend/src/components/PantallaIngreso.tsx`; regresión UI-04 aprobada. |

**Solicitud de corrección:** conservar el comentario solo en el código y verificar la pantalla de ingreso en el navegador. **Estado:** corregido en copia local, pendiente de integrar por el proyecto original.

## DEF-03 — Avisos de seguridad en dependencias bloqueadas

| Campo del machote | Registro |
|---|---|
| Código | DEF-03 |
| Hardware y software | Composer 2.10.1, npm 11.19.0, PHP 8.4.23, Node 26.7.0 |
| Sistema operativo | Windows 11 Home Single Language |
| Navegador | No aplica: auditoría de dependencias |
| Resolución | No aplica |
| Comentarios | Auditorías contra los lockfiles instalados el 25 de noviembre de 2026 |
| Nombre | Dependencias con avisos publicados |
| Descripción | `composer audit --no-dev` informó 9 avisos en 6 paquetes de producción; `npm audit --omit=dev` informó 1 aviso alto en Vite. La mayoría de los avisos PHP no traía severidad clasificada en la salida. |
| Encargado | Equipo SC02 para seguimiento; mantenimiento del producto para actualizar |
| Precondiciones | `composer install` y `npm ci` terminados |
| Pasos | Ejecutar las dos auditorías y revisar los resultados JSON |
| Resultado esperado | Cero avisos altos/críticos sin tratamiento para liberación |
| Resultado obtenido | Avisos presentes; no se intentó explotarlos ni se determinó exposición de cada ruta |
| Prioridad | Alta antes de despliegue |
| Severidad | Por determinar según exposición; npm clasifica Vite como alta |
| Notas | `qa/evidencia/composer_audit.json` y `qa/evidencia/npm_audit.json` |

**Solicitud de corrección:** actualizar dependencias a versiones corregidas tras revisar compatibilidad, repetir auditorías y suites; documentar mitigaciones de cualquier aviso que permanezca. **Estado:** abierto.

## DEF-04 — README describe una versión anterior

| Campo del machote | Registro |
|---|---|
| Código | DEF-04 |
| Hardware y software | Repositorio Git en commit fijado |
| Sistema operativo | Windows 11 Home Single Language |
| Navegador | No aplica: revisión documental |
| Resolución | No aplica |
| Comentarios | Comparación entre `README.md`, `frontend/src/App.tsx`, rutas y pruebas actuales |
| Nombre | Estado de funciones y conteos de pruebas desactualizados |
| Descripción | El README afirma que faltan pantallas de ingreso, publicación y moderación, aunque el código actual contiene rutas y componentes para ellas; también informa 209/68 pruebas, mientras la ejecución actual contó 292/365. |
| Encargado | Mantenimiento del proyecto |
| Precondiciones | Código del commit fijado |
| Pasos | Leer “Lo que falta” y “Tests” del README; inspeccionar `App.tsx`, rutas y suites |
| Resultado esperado | Documentación coherente con la versión entregada |
| Resultado obtenido | Inconsistencia documental |
| Prioridad | Media |
| Severidad | Baja: riesgo de planificar mal el alcance y defender información obsoleta |
| Notas | La matriz de este ciclo usa el código y resultados ejecutados. |

**Solicitud de corrección:** actualizar “Estado actual”, “Lo que falta” y conteos, y vincularlos a una versión concreta. **Estado:** abierto.
