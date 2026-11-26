# Proyecto de pruebas de QA — RoomSearch

Este repositorio reúne el sistema bajo prueba **Roomies San Carlos** y el ciclo de control de calidad del grupo SC02 (ISW-622, Universidad Técnica Nacional).

- **Código base:** [RoomSearch](https://github.com/SebasHernandezG/RoomSearch), commit `3bbcb036b9f1211a4b2ae61f2261c3435ef7a0b9`.
- **Correcciones del ciclo:** ficha de inmueble en blanco (DEF-01) y comentario visible en ingreso (DEF-02).
- **Documentación:** [plan](qa/Plan_de_pruebas_RoomSearch.pdf), [informe](qa/Informe_de_pruebas_RoomSearch.pdf) y [anexos](qa/Anexos_RoomSearch.pdf), con sus fuentes Markdown.
- **Evidencia:** `qa/evidencia/` y scripts reproducibles en `qa/scripts/`.
- **Verificación propia:** [guía para ejecutar las pruebas y comprobar tres flujos en Chrome](qa/VERIFICAR_TU_MISMO.md).
- **Aporte de Laura:** [validación manual reservada](qa/APORTE_DE_LAURA.md); sus resultados se incorporarán cuando ella la ejecute y haga su commit como `Paty-FN`.

## Resultados observados

| Comprobación | Resultado |
|---|---:|
| PHPUnit, backend completo | 292/292 |
| Pruebas unitarias de dominio | 37/37 |
| Vitest, frontend | 365/365 |
| Recorrido propio de API e interfaz | 10/10 |

El informe conserva los hallazgos abiertos de dependencias (DEF-03) y documentación (DEF-04). El cierre del ciclo de QA no equivale a aprobación de despliegue en producción.

Una segunda ejecución desde este repositorio, el 26 de noviembre, volvió a pasar 292/292, 365/365 y 10/10. Sus salidas están en `qa/evidencia/phpunit_repeticion_repositorio.txt`, `vitest_repeticion_repositorio.txt` y `resultados_e2e.json`.

## Reproducir

El [README de RoomSearch](README.md) explica cómo levantar MySQL, Laravel y Vite. Después, con los servicios y datos semilla listos:

```powershell
cd backend
php artisan test --compact
cd ..\frontend
npm run test -- --testTimeout 15000
cd ..
python qa\scripts\ejecutar_recorrido.py
```

El recorrido usa Chrome y Playwright y escribe resultados en `qa/evidencia/`. La versión académica comprimida para la plataforma UTN se conserva fuera de este repositorio. Los PDFs públicos omiten los teléfonos del equipo.
