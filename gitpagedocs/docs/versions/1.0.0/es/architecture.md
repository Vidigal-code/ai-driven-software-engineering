# Arquitectura

El backend usa Java 21, Spring Boot 4.2, Spring Security, Spring Data JPA, Flyway y PostgreSQL 17. Los controladores traducen HTTP; los servicios aplican reglas y transacciones; los repositorios guardan los datos. La API cubre autenticación, libros, usuarios, panel y documentación OpenAPI.

El frontend usa React 19, TypeScript 5.9, Vite 7 y Feature-Sliced Design. React Query gestiona el estado remoto; los formularios usan React Hook Form y Zod. El Studio usa una máquina de estados y React Flow para demostrar escenarios de trabajo sin ejecutar código arbitrario en el navegador.

```mermaid
flowchart LR
  accTitle: Arquitectura de la biblioteca y del Studio
  accDescr: El frontend usa una API Spring Boot con PostgreSQL; el Studio ejecuta una simulación local separada.
  UI["Frontend React"] --> API["API Spring Boot"]
  API --> DB[("PostgreSQL")]
  UI --> Studio["Engineering Workflow Studio"]
  Studio --> Sim["Simulación local"]
```

La autorización y la validación del servidor son la fuente de autoridad; los controles visuales no las sustituyen. Consulte la [arquitectura completa](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/architecture.md), los [contratos de seguridad](https://github.com/Vidigal-code/ai-driven-software-engineering/blob/main/docs/security.md) y las [especificaciones](https://github.com/Vidigal-code/ai-driven-software-engineering/tree/main/specs) para más detalles.
