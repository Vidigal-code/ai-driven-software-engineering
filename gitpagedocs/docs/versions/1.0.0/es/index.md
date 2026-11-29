# Biblioteca y Engineering Workflow Studio

Este proyecto combina un sistema de gestión de biblioteca con un **Engineering Workflow Studio**. El registro, la autenticación, los libros y el panel usan una API real. El Studio simula de forma interactiva un proceso de ingeniería; sus estados y registros de demostración no prueban una ejecución de CI ni un despliegue de producción.

## Acceso e inicio

El entorno completo ejecuta frontend, backend y PostgreSQL con Docker Compose. Desde la raíz del repositorio, inicialice la configuración local e inicie los servicios:

```sh
node scripts/init-env.mjs
docker compose up --build -d
```

El script crea un `.env` ignorado por Git. Consulte el [README del proyecto](https://github.com/Vidigal-code/ai-driven-software-engineering#readme) para crear un administrador, configurar puertos y abrir los servicios. Las contraseñas y los tokens permanecen en el entorno local.

## Para continuar

- [Arquitectura detallada](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/architecture.md) y [seguridad](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/security.md).
- [Flujo de desarrollo](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/development-workflow.md) y [resultados de validación](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation.md).

Versión de la documentación del proyecto: **1.0.0**. Visor: **GitPageDocs 0.0.32**.
