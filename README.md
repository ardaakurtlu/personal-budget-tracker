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

Transaction API with PostgreSQL storage, tests, Docker Compose, CI, GHCR image publishing, and React frontend are ready. Next: frontend CI integration, deployment, and observability.


## Running locally

```powershell
Copy-Item .env.example .env
docker compose up --build
 
 Frontend: http://localhost:3000

API docs: http://localhost:8000/docs

Edit `.env` to set your own database password before the first run.


