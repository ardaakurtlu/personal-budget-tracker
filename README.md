# Personal Budget Tracker

A personal income and expense tracking web application built as a hands-on project for learning software delivery and DevOps practices.

## Planned stack

- Frontend: React, TypeScript, and Vite
- API: Python and FastAPI
- Database: PostgreSQL
- Local orchestration: Docker Compose
- Quality and delivery: automated tests, GitHub Actions, and image security checks
- Later stages: Terraform, deployment, and observability

## Initial goals

- Create income and expense records
- List and filter transactions
- View monthly totals and spending by category

## Learning approach

The application will run locally first. Each stage will document what problem a tool solves, how to verify it, and how to investigate failures.

## Status
Transaction API with PostgreSQL storage, tests, Docker Compose, CI, and GHCR image publishing are ready. Next: deployment and observability.


## Running locally

```powershell
Copy-Item .env.example .env
docker compose up --build
```

The API is available at http://localhost:8000/docs.

Edit `.env` to set your own database password before the first run.
