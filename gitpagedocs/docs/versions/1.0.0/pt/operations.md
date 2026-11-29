# Operação e validação

Para desenvolvimento, use o JDK 21 e Maven Wrapper no backend, Node.js 22.12+ e npm no frontend. Os testes de integração do backend precisam de Docker e PostgreSQL. O `.env` da raiz é lido pelo Compose e não deve ser publicado nem copiado para este site.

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

No Windows, use `mvnw.cmd`. Consulte o [guia de testes](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/testing.md) para pré-requisitos. Os [resultados de validação](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation.md) e as [atualizações](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/validation-updates.md) registram execuções reais e suas limitações; o Studio continua sendo uma simulação educativa.

O endpoint `/actuator/health` consulta a API, não garante a saúde de todos os containers. Para operações completas, verifique também `docker compose ps` e o smoke descrito no README.
