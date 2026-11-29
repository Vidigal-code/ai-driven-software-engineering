# Library and Engineering Workflow Studio

This project combines a library management system with an **Engineering Workflow Studio**. Registration, authentication, books, and the dashboard use a real API. The Studio interactively simulates an engineering process; its demonstration states and logs are not evidence of a CI run or production deployment.

## Access and setup

The complete environment runs the frontend, backend, and PostgreSQL through Docker Compose. From the repository root, initialize the local configuration and start the services:

```sh
node scripts/init-env.mjs
docker compose up --build -d
```

The script creates a Git-ignored `.env`. Read the [project README](https://github.com/Vidigal-code/ai-driven-software-engineering#readme) for administrator bootstrap, ports, and service URLs. Passwords and tokens stay in the local environment.

## Continue reading

- [Detailed architecture](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/architecture.md) and [security](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/security.md).
- [Development workflow](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/development-workflow.md) and [validation results](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation.md).

Project documentation version: **1.0.0**. Viewer: **GitPageDocs 0.0.32**.
