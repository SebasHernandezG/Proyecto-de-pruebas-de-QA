# Listas de chequeo — ciclo QA de RoomSearch

**Grupo SC02 · 26 de noviembre de 2026.** `Sí` significa verificado en esta sesión; `Pendiente` no se presenta como aprobado.

## Preparación y trazabilidad

| Control | Estado | Evidencia/observación |
|---|---|---|
| Aplicación definida, documentada y en desarrollo | Sí | Repositorio, README, código y backlog |
| Commit del sistema bajo prueba fijado | Sí | `3bbcb036b9f1211a4b2ae61f2261c3435ef7a0b9` |
| Datos semilla disponibles | Sí | 3 cuentas y 19 inmuebles activos |
| MySQL 8.4 saludable | Sí | Contenedor de Docker y migraciones ejecutadas |
| Criterios de aceptación por tipo definidos | Sí | `plan_pruebas.md` |
| Requisitos enlazados con casos | Sí | Matriz del plan |
| README coincide con código actual | Pendiente | DEF-04 |

## Ejecución

| Control | Estado | Evidencia/observación |
|---|---|---|
| Suite unitaria de dominio | Sí | 37/37 |
| Suite completa de backend | Sí | 292/292, 1576 aserciones |
| Suite completa de frontend tras correcciones | Sí | 365/365, `evidencia/vitest_regresion.txt` |
| Casos propios de API y navegador | Sí | 10/10, `evidencia/resultados_e2e.json` |
| Casos negativos de validación y acceso | Sí | API-03, SEG-01, SEG-02 |
| Regresión de los defectos corregidos | Sí | UI-02 y UI-04 aprobados después del cambio |
| TypeScript, ESLint, Prettier y build | Sí | Comandos ejecutados sin errores |
| Auditoría de dependencias | Sí | JSON de Composer y npm; DEF-03 abierto |
| Seguridad de servidor de producción (HTTPS/CSP) | Pendiente | No hay servidor de producción configurado |
| Prueba con usuarios reales | Pendiente | Revisión instrumentada, sin participantes externos |

## Cierre y entrega

| Control | Estado | Observación |
|---|---|---|
| Plan e informe con apartados del PDF de la asignatura | Sí | Archivos en `qa/` |
| Casos de prueba con campos del machote | Sí | `casos_prueba.md` |
| Defectos con campos del machote | Sí | `defectos.md` |
| Evidencia visual y resultados automáticos | Sí | `qa/evidencia/` |
| Defectos abiertos claramente separados de corregidos | Sí | DEF-03/04 abiertos; DEF-01/02 corregidos localmente |
| Archivo comprimido con documentación y fuente | Sí | `Entrega_RoomSearch_SC02.zip`, generado tras la inspección final |
| Revisión de nombres, correos, teléfonos y grupo | Pendiente de revisión del grupo | Datos recibidos del usuario |
| Subida a plataforma UTN | Pendiente | Acción del grupo en su cuenta de curso |
| Defensa sobre el código | Pendiente | Preparar demostración de casos y defectos |
