# Biblioteca e Engineering Workflow Studio

Este projeto combina um sistema de gerenciamento de acervo com um **Engineering Workflow Studio**. Cadastro, autenticação, livros e dashboard consomem uma API real. O Studio apresenta uma simulação interativa do processo de engenharia; seus estados e logs de demonstração não comprovam execução de CI ou produção.

## Acesso e início

O ambiente completo usa frontend, backend e PostgreSQL no Docker Compose. Na raiz do repositório, inicialize a configuração local e suba os serviços:

```sh
node scripts/init-env.mjs
docker compose up --build -d
```

O script cria um `.env` ignorado pelo Git. Consulte o [README do projeto](https://github.com/Vidigal-code/ai-driven-software-engineering#readme) para criar um administrador, configurar portas e abrir os serviços. Senhas e tokens ficam apenas no ambiente local.

## Onde continuar

- [Arquitetura detalhada](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/architecture.md) e [segurança](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/security.md).
- [Fluxo de desenvolvimento](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/development-workflow.md) e [resultados de validação](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation.md).

Versão da documentação do projeto: **1.0.0**. Visualizador: **GitPageDocs 0.0.32**.
