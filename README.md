# Sudani Business Sales Enablement Portal

Enterprise sales enablement portal for Sudani Business. See
[`docs/final-report.md`](docs/final-report.md) for the full architecture,
security, UX, content, DevOps, team, hosting, and roadmap decisions, and
[`CLAUDE.md`](CLAUDE.md) for the condensed MVP scope this repo currently
targets (Roadmap Stage 1).

## Repo layout

```
/
├── docs/final-report.md   # authoritative source
├── frontend/                # Next.js / React / TypeScript
├── backend/                  # .NET 8 modular monolith
├── infra/dev/                 # Bicep IaC, Dev environment
└── CLAUDE.md
```

## Stage 1 (MVP) scope

Discover + Sell hubs, Products/Services/FAQs content, Entra ID auth for
internal users only, keyword search only. Full detail in `CLAUDE.md`.

## Getting started

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Backend

```bash
cd backend
dotnet restore
dotnet run --project src/SudaniBusiness.Api
```

### Infra (Dev)

See [`infra/dev/README.md`](infra/dev/README.md).
