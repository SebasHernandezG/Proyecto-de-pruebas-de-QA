# Plan de pruebas — Roomies San Carlos (RoomSearch)

**Universidad Técnica Nacional · Ingeniería en Software · ISW-622 Pruebas de Software**  
**Grupo:** SC02 · **Profesor:** Andrés Joseph Jiménez Leandro  
**Versión del plan:** 1.0 · **Fecha:** 25 de noviembre de 2026  
**Sistema bajo prueba:** commit original `3bbcb036b9f1211a4b2ae61f2261c3435ef7a0b9` de `RoomSearch/main`; la copia evaluada y sus correcciones se registran en este repositorio de QA.

## Tabla de contenidos

1. Datos generales y equipo
2. Introducción: propósito y alcance
3. Estrategia de pruebas
4. Recursos, calendario y riesgos
5. Criterios de evaluación
6. Trazabilidad y entregables

## 1. Datos generales y equipo

**Nombre del proyecto:** Roomies San Carlos (repositorio RoomSearch).  
**Nombre del grupo:** SC02.  
**Objetivo del sistema:** permitir descubrir y publicar opciones de vivienda compartida en San Carlos, con búsqueda geográfica, gestión de publicaciones y moderación por roles.

| Nombre | Rol en el ciclo | Correo UTN | Teléfono |
|---|---|---|---|
| Jefry Sebastián Hernández González | Coordinador; API, automatización y regresión | jesehernandezgo@est.utn.ac.cr | Reservado para entrega UTN |
| Laura Martínez Pérez | Casos funcionales, usabilidad y revisión del informe | lamartinezpe@est.utn.ac.cr | Reservado para entrega UTN |

La asignación de actividades distribuye el trabajo del ciclo; ambos integrantes revisan los resultados y participan en la defensa.

## 2. Introducción

### 2.1 Propósito

Este plan define alcance, tipos de prueba, recursos, responsables, calendario, riesgos y umbrales de aceptación para un ciclo de QA de RoomSearch. El resultado esperado es evidencia repetible de la calidad de la versión examinada, con defectos registrados y decisión de cierre sustentada en los resultados.

### 2.2 Alcance

Se examinan las funciones implementadas en la versión fijada: consulta pública de inmuebles, filtros y búsqueda por radio; navegación mapa–lista–detalle; registro e inicio de sesión; permisos de inquilino, arrendador y administrador; publicación y moderación mediante API. Se incluyen validación de entradas, regresión, seguridad de acceso y dependencias, accesibilidad automatizada y revisión de usabilidad móvil.

Quedan fuera de los criterios de aprobación las funciones futuras sin implementación completa (por ejemplo, solicitudes de contacto persistentes, favoritos persistentes, auditoría de moderación y despliegue de producción). Se documentan como pendientes del producto, sin contarlas como fallos de una función terminada. El código y el README se contrastan porque este último describe un estado anterior del frontend.

La unidad de evaluación es la copia local de `main` en el commit indicado, con datos semilla de demostración. No se realiza una prueba de penetración exhaustiva ni una prueba de carga de producción.

## 3. Estrategia de pruebas

### 3.1 Roles y responsabilidades

El coordinador prepara el entorno, ejecuta pruebas automáticas de API, seguridad de roles y regresión, conserva logs y consolida la decisión. La segunda integrante revisa casos de interfaz, pasos reproducibles, accesibilidad, claridad de mensajes y consistencia del informe. Ambos clasifican defectos, acuerdan prioridad y verifican correcciones antes del cierre.

### 3.2 Tipos y técnicas

| Tipo | Técnica y objeto | Evidencia |
|---|---|---|
| Unitaria | Suite de módulos de dominio; valores límite y estados | PHPUnit, conteos y aserciones |
| Funcional | Caja negra sobre API y Chrome; clases válidas e inválidas, navegación | Script `qa/scripts/test_recorrido.py`, JSON y capturas |
| Regresión | Repetición del recorrido afectado y de Vitest tras correcciones | JSON final y log de Vitest |
| Seguridad | Acceso sin token, autorización por rol, validación de entrada, auditoría de paquetes | HTTP 401/403/422, `composer audit`, `npm audit` |
| Usabilidad y accesibilidad | Recorrido móvil a 390 × 844, lista–detalle, desbordamiento horizontal, suite axe y revisión heurística | Capturas, lista de chequeo, Vitest |

### 3.3 Herramientas

PHP 8.4.23, Laravel/PHPUnit, Node 26.7.0, Vitest, TypeScript, ESLint, Prettier, Docker con MySQL 8.4, Google Chrome 158 con Playwright, Composer Audit y npm Audit. El navegador usa Windows 11 Home Single Language, CPU Intel Core i5-12450H y 15,7 GB de RAM. Las pruebas automáticas de interfaz usan 390 × 844 píxeles; la revisión de ingreso usa 1366 × 768.

### 3.4 Entregables

1. Plan de pruebas con alcance, estrategia, calendario, riesgos y criterios.
2. Catálogo de casos con pasos, precondiciones, resultado esperado y prioridad.
3. Informe con resultados de las cinco categorías exigidas, evaluación y recomendaciones.
4. Registro de defectos, listas de chequeo y evidencia: resultados JSON, logs, auditorías y capturas.
5. Archivo comprimido con documentación y código fuente de la versión probada.

## 4. Recursos, calendario y riesgos

| Fecha (Costa Rica) | Actividad | Responsable | Salida |
|---|---|---|---|
| 25 nov 2026 | Congelar commit, instalar entorno, revisar requisitos y ejecutar línea base | Jefry | Inventario y resultados iniciales |
| 26 nov 2026 | Ejecutar casos API/interfaz, seguridad y usabilidad; registrar defectos | Ambos | Casos y evidencia |
| 27 nov 2026 | Corregir defectos de alcance acotado y repetir regresión; revisar documentos | Ambos | Informe y anexos revisados |
| 28 nov 2026 | Inspección final, empaquetado y ensayo de defensa | Ambos | Entrega lista dentro del límite de tres días |

| Riesgo | Impacto | Mitigación |
|---|---|---|
| README desactualizado | Alcance incorrecto | Usar código y rutas del commit como fuente de verdad; registrar diferencia documental |
| MySQL no disponible | Bloquea pruebas de API y espaciales | Usar contenedor MySQL 8.4 y verificar salud antes de ejecutar |
| Tiempo de ejecución de axe en Windows/OneDrive | Falsos fallos por timeout | Registrar timeout inicial; repetir con 15 s sin cambiar aserciones |
| Dependencias con avisos | Riesgo de seguridad residual | Auditar, clasificar, recomendar actualización y no declarar aptitud de producción |
| Plazo de tres días | Cobertura incompleta | Priorizar flujo principal y permisos; dejar explícitas las exclusiones |

## 5. Criterios de evaluación

Los umbrales se aplican por tipo de prueba, como pide la guía del curso. Un caso bloqueado por el entorno no se cuenta como aprobado.

| Tipo | Umbral mínimo de éxito | Condición de bloqueo |
|---|---|---|
| Unitarias | 100 % de pruebas ejecutadas aprobadas | Fallo de regla de negocio |
| Funcionales | ≥ 90 % de casos priorizados y 100 % de los críticos | Flujo principal inaccesible |
| Regresión | 100 % de casos corregidos y suite afectada aprobada | Reaparición del defecto |
| Seguridad | 100 % de controles de acceso previstos y 0 avisos críticos/altos sin tratamiento para liberar | Bypass de autorización o dependencia de riesgo alto sin decisión |
| Usabilidad | ≥ 80 % de tareas de recorrido completadas; 0 desbordamientos a 390 px; 0 fallos automatizados de accesibilidad en el alcance | Tarea principal imposible en móvil |

La decisión de **cierre del ciclo de QA** puede ser “completado con pendientes” aunque la aplicación no cumpla criterios para producción. No se confunden esos dos resultados.

## 6. Trazabilidad

| Requisito o regla | Casos/evidencia |
|---|---|
| RF-3.3 búsqueda por radio | API-04, UI-01, PHPUnit `PropertyRadiusQueryTest` |
| RF-4.1 filtros | API-02, API-03, PHPUnit `PropertyFiltersTest` |
| RF-1.1 identidad | UI-03, PHPUnit `AuthApiTest` |
| RF-2.1 publicación | PHPUnit `PublishPropertyFlowTest` |
| RF-7.1 moderación | SEG-02, PHPUnit `ModerationQueueTest` |
| RNF-05 roles y límites | SEG-01, SEG-02, PHPUnit `RoleMiddlewareTest` y `RateLimitApiTest` |
| RNF-11 accesibilidad | UI-01, UI-02, pruebas axe de Vitest |

Los identificadores API, SEG y UI se describen en `casos_prueba.md`. La matriz se limita a requisitos con código verificable en el commit fijado.

