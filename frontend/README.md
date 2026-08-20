# Sudani Business Portal — Frontend

Next.js / React / TypeScript frontend for the Sudani Business Sales
Enablement Portal (Roadmap Stage 1). See the repo root
[`README.md`](../README.md) and [`CLAUDE.md`](../CLAUDE.md) for scope and
architecture context, and [`docs/final-report.md`](../docs/final-report.md)
for the full authoritative decisions.

## Develop

```bash
npm install
npm run dev
```

Runs at http://localhost:3000. Health check at `/api/health`.

## Structure

- `src/app/page.tsx` — homepage linking to the Discover and Sell hubs.
- `src/app/discover`, `src/app/sell` — hub placeholder pages.
- `src/app/api/health` — health-check endpoint.
- `src/lib/hubs.ts` — Stage 1 hub list (don't add hubs without checking
  `CLAUDE.md` scope first).
