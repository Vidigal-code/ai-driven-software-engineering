# Operations and validation

Development needs JDK 21 and Maven Wrapper for the backend, plus Node.js 22.12+ and npm for the frontend. Backend integration tests need Docker and PostgreSQL. The root `.env` is consumed by Compose and must never be published or copied into this site.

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

On Windows, use `mvnw.cmd`. See the [testing guide](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/testing.md) for prerequisites. [Validation results](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation.md) and [updates](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation-updates.md) record real runs and limitations; the Studio remains an educational simulation.

The `/actuator/health` endpoint checks the API, not every container. For the complete environment, also inspect `docker compose ps` and the README smoke procedure.

## Documentation runtime and layouts

The Pages workflow uses GitPageDocs `v0.0.33`, while this project keeps documentation version `1.0.0`. Official layout settings live in `gitpagelayouts/config.json`, which combines shared `base` settings, the `layouts` catalog and `fallbackLayoutIds`. The upstream `gitpagelayouts/templates/`, `gitpagelayouts/docs/` and `gitpagelayouts/README.md` remain available. Keep the catalog and template URLs pinned to the same runtime release in this project's `gitpagedocs/config.json`.
