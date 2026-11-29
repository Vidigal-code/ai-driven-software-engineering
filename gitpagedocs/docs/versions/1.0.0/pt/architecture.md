# Arquitetura

O backend usa Java 21, Spring Boot 4.2, Spring Security, Spring Data JPA, Flyway e PostgreSQL 17. Controllers traduzem HTTP; serviços aplicam regras e transações; repositories persistem os dados. A API expõe autenticação, acervo, usuários, dashboard e documentação OpenAPI.

O frontend usa React 19, TypeScript 5.9, Vite 7 e Feature-Sliced Design. React Query gerencia estado remoto; os formulários usam React Hook Form e Zod. O Studio usa uma máquina de estados e React Flow para demonstrar cenários de trabalho sem executar código arbitrário no navegador.

```mermaid
flowchart LR
  accTitle: Arquitetura da biblioteca e do Studio
  accDescr: O frontend usa a API Spring Boot ligada ao PostgreSQL; o Studio executa uma simulação local separada.
  UI["Frontend React"] --> API["API Spring Boot"]
  API --> DB[("PostgreSQL")]
  UI --> Studio["Engineering Workflow Studio"]
  Studio --> Sim["Simulação local"]
```

Autorização e validação são responsabilidade do servidor; controles visuais não substituem essas regras. Leia a [arquitetura completa](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/architecture.md), os [contratos de segurança](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/security.md) e as [especificações](https://github.com/Vidigal-code/ai-driven-software-engineering/tree/main/specs) para detalhes.
