# PayLink

**PayLink** is a university team project for a digital-wallet and bill-payment backend. Customers will eventually be able to pay electricity, water, mobile, and internet bills from a wallet, with safeguards for payment correctness, fees, failures, and transaction history.

> **Current status — Phase 1:** This repository contains the ASP.NET Core API foundation, an initial health endpoint and automated test, and Docker/CI setup. Payment processing, wallet operations, biller integrations, and database persistence are **not implemented yet**.

## Technology stack

- **Backend:** C# / ASP.NET Core Web API (.NET 10)
- **Database:** PostgreSQL 17
- **Tests:** xUnit
- **Containers:** Docker and Docker Compose
- **CI:** GitHub Actions

## Quick start (recommended)

**Prerequisites:** Git and Docker Desktop (or Docker Engine with the Compose plugin). Make sure Docker is running.

```bash
git clone https://github.com/OWNER/PayLink.git
cd PayLink
docker compose up --build
```

Replace `OWNER/PayLink` with this repository's actual GitHub path. The Compose setup starts the `api` and `db` services and waits for PostgreSQL to become healthy before starting the API. On first run, Docker may need to download the base images.

In a second terminal, verify the API:

```bash
curl http://localhost:8080/health
```

Expected JSON:

```json
{"status":"ok"}
```

On Windows PowerShell, you can also use:

```powershell
Invoke-RestMethod http://localhost:8080/health
```

Verify PostgreSQL independently:

```bash
docker compose exec db psql -U paylink -d paylink -c "SELECT 1;"
```

**Note:** The `/health` endpoint currently checks that the API responds; it does **not** verify that the API has established a database connection. That integration is planned for a later phase.

## Docker Compose commands

```bash
docker compose up --build     # Build and start both services
docker compose up -d          # Start in the background
docker compose ps             # Show running services
docker compose logs -f api    # Follow API logs
docker compose down           # Stop and remove containers, retain database data
```

**Warning:** `docker compose down -v` also deletes the named PostgreSQL data volume. Do not use it if you need to keep local database data.

### Local database configuration

The Compose file uses local development defaults. To override the PostgreSQL password, create a `.env` file in the repository root:

```dotenv
POSTGRES_PASSWORD=choose_a_local_development_password
```

Do **not** commit `.env` or real credentials. These settings are for local development only and are not production deployment guidance.

## Run without Docker

**Prerequisite:** .NET 10 SDK.

From the repository root:

```bash
dotnet restore
dotnet build
dotnet test
```

Run the API using the location of `PayLink.Api.csproj` in this repository:

```bash
# If the API project is in the repository root:
dotnet run --project PayLink.Api --urls http://localhost:5080

# If the API project is under src/ instead, use:
# dotnet run --project src/PayLink.Api --urls http://localhost:5080
```

Then visit `http://localhost:5080/health`.

## Automated tests

The initial xUnit test covers the `HealthStatus` helper used by the `/health` endpoint. Run all available tests with:

```bash
dotnet test
```

This initial unit test does not replace later API, database, concurrency, or payment tests.

## Continuous integration

The GitHub Actions workflow is located at `.github/workflows/ci.yml`. It runs for pushes and pull requests targeting `main` and performs:

1. .NET dependency restore
2. Release build
3. Formatting verification (`dotnet format --verify-no-changes`)
4. Automated tests (`dotnet test`)
5. Docker image build

Contributors should wait for the CI checks and another team member's review before merging a pull request into `main`.

## Repository organization

```text
PayLink/
├── .github/workflows/ci.yml  # GitHub Actions CI
├── docs/                     # Requirements, diagrams, AI prompt log
├── PayLink.Api/              # ASP.NET Core API (or src/PayLink.Api/)
├── PayLink.Tests/            # xUnit tests (or tests/PayLink.Tests/)
├── Dockerfile                # API image build
├── .dockerignore             # Docker build exclusions
├── .gitignore                # Git exclusions
├── compose.yaml              # API + PostgreSQL services
└── PayLink.slnx              # .NET solution
```

The exact API/test folder locations depend on the repository layout; the checked-in `Dockerfile` and `.slnx` are the authoritative references.

## Collaboration

- Use a separate branch for each task; do not push directly to `main`.
- Open a pull request with a short description and relevant test evidence.
- Have a teammate review changes before merging.
- Keep user stories, diagrams, and the AI prompt log under `docs/`.
- Do not commit passwords, real personal information, or generated build outputs.

## Project phases

- **Phase 1 — November 25, 2026:** Requirements and design documents, DevOps foundation, and AI prompt log.
- **Phase 2 — December 18, 2026:** Complete payment backend, biller mocks, expanded tests, design patterns, and deployment work.

The submission is graded from the repository tag `phase-1` for Phase 1. Create that tag only after the team has reviewed and merged the final deliverables.
