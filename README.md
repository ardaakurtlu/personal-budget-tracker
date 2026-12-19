# Personal Budget Tracker

A full-stack personal income and expense tracking application built as a hands-on DevOps & software delivery project.

## Tech Stack

- **Frontend:** React, TypeScript, Vite (served via Nginx in Docker)
- **Backend API:** Python, FastAPI, SQLAlchemy, Pydantic
- **Database:** PostgreSQL 16
- **Containers & Local Orchestration:** Docker, Docker Compose (dev & staging)
- **CI/CD & Security:** GitHub Actions, pytest, ESLint, Trivy (persistent SARIF, Artifacts, Job Summary), GHCR
- **Observability:** Prometheus (`/metrics`, alert rules), Grafana (provisioned datasource & RED dashboard)

## Architecture

```mermaid
flowchart LR
    Browser --> Frontend[Frontend :3000]
    Frontend --> API[FastAPI :8000]
    API --> DB[(PostgreSQL)]
    Prometheus[Prometheus :9090] -->|scrape /metrics| API
    Grafana[Grafana :3001] -->|PromQL| Prometheus
```

## Running Locally (Development + Observability)

```powershell
Copy-Item .env.example .env
# Edit .env and set your own POSTGRES_PASSWORD
docker compose up --build -d
```

- **Frontend:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs
- **API Metrics:** http://localhost:8000/metrics
- **Prometheus (Targets & Alerts):** http://localhost:9090
- **Grafana (`admin` / `admin`):** http://localhost:3001 (auto-provisioned **Budget API Overview** RED dashboard)

## CI/CD & Container Security

Every push to `main` and every pull request runs `.github/workflows/ci.yml`:

1. **Backend tests:** `pytest` (API health, transactions, and `/metrics` endpoint)
2. **Frontend checks:** `npm ci`, `npm run lint`, `npm run build`
3. **Docker builds:** Builds both `api` and `frontend` images
4. **Trivy security scan:** Scans both images for fixable `CRITICAL` and `HIGH` CVEs, fails the pipeline on findings, and persists reports to:
   - **GitHub Security → Code scanning** (SARIF per component: `trivy-api`, `trivy-frontend`)
   - **GitHub Actions → Artifacts** (`.sarif` + `.txt`, retained 30 days)
   - **GitHub Actions → Job Summary** (Markdown summary with collapsible table)
5. **Publish to GHCR:** On `main` push, publishes immutable `:<git-sha>` and `:latest` images to `ghcr.io`.

## Staging & Rollback Practice

`docker-compose.staging.yml` runs pre-built, scanned images from GHCR instead of building locally:

```powershell
# Deploy latest
docker compose -p budget-staging -f docker-compose.staging.yml pull
docker compose -p budget-staging -f docker-compose.staging.yml up -d

# Rollback to a previous commit SHA
$env:IMAGE_TAG = "<previous-commit-sha>"
docker compose -p budget-staging -f docker-compose.staging.yml up -d
```

## Database Backup & Recovery

```powershell
# Backup
docker compose -p budget-staging -f docker-compose.staging.yml exec -T db sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" --clean --if-exists > /tmp/backup.sql'
docker compose -p budget-staging -f docker-compose.staging.yml cp db:/tmp/backup.sql ./backup.sql

# Restore
docker compose -p budget-staging -f docker-compose.staging.yml cp ./backup.sql db:/tmp/backup.sql
docker compose -p budget-staging -f docker-compose.staging.yml exec -T db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -f /tmp/backup.sql'
```