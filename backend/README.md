# Sudani Business Portal — Backend

.NET 8 modular-monolith API for the Sudani Business Sales Enablement
Portal (Roadmap Stage 1). See the repo root [`README.md`](../README.md)
and [`CLAUDE.md`](../CLAUDE.md) for scope and architecture context, and
[`docs/final-report.md`](../docs/final-report.md) for the full
authoritative decisions.

## Develop

```bash
dotnet restore
dotnet run --project src/SudaniBusiness.Api
```

Health check at `GET /api/health`.

## Test

```bash
dotnet test
```

## Structure

- `src/SudaniBusiness.Api` — the API host (Program.cs, controllers,
  auth/DI wiring). Content-domain modules (Discover, Sell, etc.) get
  their own project under `src/` as they're built — no module projects
  exist yet since Stage 1 starts with health check + auth only.
- `tests/SudaniBusiness.Api.Tests` — xUnit tests.
