# Operación y validación

El desarrollo necesita JDK 21 y Maven Wrapper para el backend, además de Node.js 22.12+ y npm para el frontend. Las pruebas de integración del backend necesitan Docker y PostgreSQL. Compose usa el `.env` de la raíz; nunca debe publicarse ni copiarse a este sitio.

```sh
cd backend
./mvnw verify
```

```sh
cd frontend
npm ci
npm run lint
npm run typecheck
npm run test:coverage
npm run build
npm run test:e2e
```

En Windows, use `mvnw.cmd`. Consulte la [guía de pruebas](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/testing.md) para los requisitos previos. Los [resultados de validación](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation.md) y sus [actualizaciones](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation-updates.md) registran ejecuciones reales y limitaciones; el Studio sigue siendo una simulación educativa.

El endpoint `/actuator/health` comprueba la API, no todos los contenedores. Para revisar el entorno completo, consulte también `docker compose ps` y el procedimiento de smoke del README.
