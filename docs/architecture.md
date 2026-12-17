# Architecture and Roadmap

## Product

A personal web application for recording income and expenses, reviewing transactions, and understanding monthly spending.

## Initial scope

- Create income and expense transactions
- List and filter transactions by date and category
- Show monthly income, expenses, and balance
- Display spending totals by category

## Planned architecture

```mermaid
flowchart LR
    Browser[Web browser] --> Frontend[React and TypeScript]
    Frontend -->|HTTP API| API[FastAPI]
    API --> Database[(PostgreSQL)]
    ```

## Local development

Docker Compose will run the frontend, API, and database locally. The browser will access the frontend, and the frontend will send API requests to FastAPI. The API will read and write transaction data in PostgreSQL.

## Delivery and operations roadmap

1. Define the application behavior and data model.
2. Build the API and database locally.
3. Add the web interface and connect it to the API.
4. Add automated tests and code quality checks.
5. Build and scan container images.
6. Add a GitHub Actions CI pipeline.
7. Deploy to a staging environment and practice rollback.
8. Add infrastructure automation, monitoring, backups, and recovery exercises.

## Learning goals

- Understand how application components communicate.
- Practice reviewing changes through branches and pull requests.
- Make builds and deployments repeatable.
- Detect failures and recover from them safely.
- Document operational decisions and procedures.