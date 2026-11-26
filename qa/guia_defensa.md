# Guía breve para la defensa

**Proyecto:** Roomies San Carlos · **Grupo:** SC02 · **Profesor:** Andrés Joseph Jiménez Leandro. La guía del curso indica defensa el sábado 5 de diciembre de 2026 y vestimenta formal.

## Orden sugerido (8–10 minutos)

1. **Sistema y alcance (1 min):** Laravel API, React/Vite y MySQL 8.4; explicar que el producto sigue en desarrollo. Mostrar el commit fijado y la matriz de trazabilidad.
2. **Plan (2 min):** cinco tipos de prueba, responsables, calendario de tres días, riesgos y umbrales independientes.
3. **Ejecución (3 min):** mostrar 37/37 unitarias de dominio, 292/292 backend, 365/365 frontend y el recorrido propio 10/10. Abrir las capturas de mapa, lista, ficha e ingreso.
4. **Defectos y regresión (2 min):** explicar por qué el hook condicional dejaba en blanco la ficha y cómo se movió; explicar el comentario JSX visible. Mostrar los casos UI-02/UI-04 antes y después y la regresión.
5. **Cierre (1–2 min):** controles 401/403/422 aprobados, auditoría de dependencias con avisos, README desactualizado, decisión “ciclo completado con pendientes; no liberar todavía”.

## Preguntas que conviene poder responder

- **¿Por qué MySQL real?** La búsqueda por radio depende de funciones e índices espaciales de MySQL que SQLite no reproduce.
- **¿Qué distingue 401, 403 y 422?** Falta de autenticación, falta de permiso y entrada inválida, respectivamente.
- **¿Por qué 5 s y 15 s en Vitest?** La primera corrida de axe agotó el límite local; al repetir con 15 s pasaron las mismas aserciones, sin cambiar la lógica de prueba.
- **¿Está listo para producción?** No. Quedan avisos de dependencias y falta verificar HTTPS/CSP en un servidor de producción.
- **¿Se probaron favoritos o contacto persistente?** No se contaron como funciones terminadas en esta versión.
- **¿Se hizo prueba con usuarios reales?** No; se hizo revisión heurística instrumentada y se declara esa limitación.

La demostración en vivo más rápida es `python qa/scripts/ejecutar_recorrido.py` desde la raíz con MySQL y dependencias preparados: dura alrededor de 20–30 segundos y deja JSON/capturas verificables. No hace falta ejecutar las 292 pruebas durante toda la defensa; el log se adjunta.
