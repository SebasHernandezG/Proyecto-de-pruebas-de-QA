# Cómo usar esta entrega

1. Abrir `Plan_de_pruebas_RoomSearch.pdf`, `Informe_de_pruebas_RoomSearch.pdf` y `Anexos_RoomSearch.pdf`.
2. Consultar `evidencia/` para el JSON del recorrido, logs, auditorías y capturas.
3. El código fuente de RoomSearch está en la raíz del ZIP. Las dos correcciones locales están en `frontend/src/components/detalle/PantallaDetalle.tsx` y `frontend/src/components/PantallaIngreso.tsx`.
4. Los teléfonos se omiten de esta versión pública. El archivo comprimido para la plataforma UTN, con datos completos, se conserva fuera de este repositorio. La carga en la plataforma y la defensa requieren la acción del grupo.

## Reproducir las pruebas en esta computadora

La guía principal para repetir suites y probar tres flujos manualmente es `qa/VERIFICAR_TU_MISMO.md`. En esta computadora el puerto 3308 ya lo usa el MySQL sembrado de la copia anterior; la guía explica cómo usarlo sin iniciar otro contenedor.

Desde la raíz de RoomSearch:

```powershell
docker compose up -d mysql
docker compose exec -T mysql mysql -uroot -proot -e "CREATE DATABASE IF NOT EXISTS roomies_testing; GRANT ALL PRIVILEGES ON roomies_testing.* TO 'roomies'@'%';"
cd backend
composer install
Copy-Item .env.example .env
php artisan key:generate
php artisan migrate --seed
php artisan test --compact
cd ..\frontend
npm ci
npm run test -- --testTimeout 15000
cd ..
python qa\scripts\ejecutar_recorrido.py
```

La orden anterior crea la base de pruebas `roomies_testing` y da permisos al usuario de desarrollo `roomies` cuando se usa un volumen nuevo. El script propio necesita Google Chrome y Python con Playwright; ambos ya están disponibles en esta computadora.

La entrega académica comprimida excluye `.env`, `.git`, `node_modules`, `vendor` y el build `dist`; conserva lockfiles y `.env.example` para reconstruir el entorno. Las auditorías reflejan los paquetes instalados en la fecha del ciclo y deben repetirse antes de liberar.

Para regenerar los PDFs desde Markdown se usan los paquetes Python `markdown` y `playwright`; los PDFs ya están incluidos.
