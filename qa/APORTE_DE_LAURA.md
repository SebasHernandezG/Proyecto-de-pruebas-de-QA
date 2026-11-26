# Aporte reservado para Laura (`Paty-FN`)

Esta guía prepara un commit que Laura puede hacer con sus propios resultados. No se le atribuyen las pruebas ya ejecutadas por Jefry ni se registran como aprobadas antes de que ella las compruebe.

1. Seguir `qa/VERIFICAR_TU_MISMO.md`, sección 3, en su propio navegador. Repetir mapa, lista, ficha e ingreso. Revisar además un ancho móvil cercano a 390 px.
2. Revisar el plan, el informe y `qa/casos_prueba.md` contra lo observado; corregir cualquier dato que no coincida. Si detecta un defecto nuevo, añadirlo a `qa/defectos.md` con pasos y evidencia.
3. Crear `qa/validacion_manual_laura.md` con fecha, entorno, casos ejecutados, resultado esperado y obtenido, capturas propias si hacen falta, y conclusión. Un resultado pendiente o fallido debe conservarse como tal.
4. Hacer su commit desde su cuenta de GitHub. Si ya tiene acceso de escritura al repositorio, puede crear una rama `laura/validacion-manual` y abrir un pull request; si no, puede hacerlo desde un fork.

Formato sugerido para el registro:

```markdown
# Validación manual de Laura

Fecha y hora:
Sistema y navegador:
Versión/commit probado:

| Caso | Pasos realizados | Esperado | Obtenido | Estado | Evidencia |
|---|---|---|---|---|---|
| UI-01 mapa/lista | | | | | |
| UI-02 ficha | | | | | |
| UI-03/04 ingreso | | | | | |

Observaciones de usabilidad y accesibilidad:
Defectos nuevos o limitaciones:
Conclusión y firma:
```

El aporte queda reservado para una ejecución genuina de Laura. La entrega privada de la UTN puede incorporar su registro una vez terminado.
