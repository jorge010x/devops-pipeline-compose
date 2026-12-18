# devops-pipeline-compose

API en Python con pruebas en contenedores y un pipeline de GitHub Actions basado en Docker Compose.

Autor: Jorge Cordova. Practica de Desarrollo y Operaciones de Software, ESPOCH.

## Como funciona

1. Un push a `main` activa el workflow `Pipeline CI-CD Docker Compose`.
2. Se valida `compose.yaml` y se construye la imagen del backend.
3. El contenedor `pruebas` consulta la API y guarda `reports/resultados.txt`.
4. El reporte queda como artefacto `reporte-pruebas`, aunque una prueba falle.

## Probar en local

    docker compose up -d --build backend
    docker compose run --rm pruebas
    docker compose down

## Rutas

- `/` estado general de la aplicacion
- `/health` salud del servicio
- cualquier otra ruta responde 404
