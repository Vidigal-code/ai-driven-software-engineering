# Architecture

The backend uses Java 21, Spring Boot 4.2, Spring Security, Spring Data JPA, Flyway, and PostgreSQL 17. Controllers translate HTTP; services apply rules and transactions; repositories persist data. The API covers authentication, books, users, a dashboard, and OpenAPI documentation.

The frontend uses React 19, TypeScript 5.9, Vite 7, and Feature-Sliced Design. React Query manages remote state; forms use React Hook Form and Zod. The Studio uses a state machine and React Flow to demonstrate workflow scenarios without executing arbitrary browser code.

```mermaid
flowchart LR
  accTitle: Library and Studio architecture
  accDescr: The frontend uses a Spring Boot API backed by PostgreSQL; the Studio runs a separate local simulation.
  UI["React frontend"] --> API["Spring Boot API"]
  API --> DB[("PostgreSQL")]
  UI --> Studio["Engineering Workflow Studio"]
  Studio --> Sim["Local simulation"]
```

Server authorization and validation remain authoritative; visual controls do not replace them. See the [full architecture](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/architecture.md), [security contracts](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/security.md), and [specifications](https://github.com/Vidigal-code/ai-driven-software-engineering/tree/main/specs) for detail.
