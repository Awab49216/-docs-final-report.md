# Sudani Business Sales Enablement Portal

Authoritative source: **`docs/final-report.md`**. Read it before making any
architecture, security, UX, content, DevOps, team, hosting, or roadmap
decision. Those decisions are closed — this file exists so every session
starts from them instead of re-deriving or re-litigating them.

## What we are building right now

**Roadmap Stage 1 (MVP)** only — report Section 19, "1. MVP" row
(Months 1-3, gate: active weekly pilot usage + zero critical security
findings). Concretely, in scope for Stage 1:

- **Discover** and **Sell** hubs only (of the five-hub IA in Section 7 —
  Support, Learn, Account are Stage 2+).
- Content types: **Products, Services, FAQs** only (of the twelve in
  Section 8 — the rest arrive as later stages need them).
- **Microsoft Entra ID** auth, **internal users only** (Sales Rep, Sales
  Manager, CX Agent, CX Supervisor, Content Owner/Admin, Portal Admin per
  Section 10). No Entra External ID / customer tier yet — that's Stage 2.
- **Keyword search only.** No Azure AI Search RAG/vector retrieval, no
  Azure OpenAI, no AI assistants — all of Section 11 is Stage 3.
- Hosted on **Azure** (Section 15's Azure-primary side only; no Sudani
  Cloud internal segment work in Stage 1).

## Explicitly NOT in scope yet (don't build ahead of the gate)

- AI/RAG, Azure OpenAI, Copilot Studio, the four assistants (Stage 3).
- Entra External ID / customer-facing auth, partner access (Stage 2/4).
- Proposal generation, objection-handling workflows, personalization
  beyond basic role (Stage 4).
- API/partner ecosystem, agentic AI (Stage 5).
- The other nine content types and three other hubs.
- Multi-repo split — see below.

## Tech stack (do not deviate without asking)

| Layer | Choice |
|---|---|
| Frontend | Next.js, React, TypeScript |
| Backend | .NET 8 modular monolith (C#, EF Core) |
| API gateway | Azure API Management |
| Database | Azure SQL (transactional) |
| Content | A licensed headless CMS (vendor TBD — not needed until content features start; ask before picking one) |
| Identity | Microsoft Entra ID (internal users, Stage 1) |
| Search | Keyword only in Stage 1; Azure AI Search hybrid retrieval is Stage 3 |
| CI/CD | GitHub (source control) + Azure Pipelines (execution) |
| IaC | Bicep |

## Repo structure (monorepo for MVP)

```
/
├── docs/final-report.md   # authoritative source, read first
├── frontend/               # Next.js app
├── backend/                 # .NET 8 modular monolith
│   ├── src/SudaniBusiness.Api/
│   └── tests/
├── infra/dev/                # Bicep, Dev environment only for now
└── CLAUDE.md
```

This is deliberately one repo for Stage 1. The DevOps strategy (report
Section 14, full detail in Phase 5) calls for splitting into the
multi-repo model once Stage 2 begins — don't pre-split now; ask before
doing so early.

## Working conventions

- Small, reviewable commits.
- Ask before any decision not already settled by the final report or by
  direct instruction — this includes picking the CMS vendor, adding
  hubs/content types/roles beyond what's listed above, and anything
  touching real Azure tenant/subscription credentials.
- The report flags the product name ("Sudani Business" vs "Sudani Cloud")
  as unresolved pending brand/marketing sign-off (Section 1, Section 20).
  Code/namespaces use the working name `SudaniBusiness` per the report's
  own Phase 2b-onward assumption — this is not a resolution of that open
  question, just a namespace.
- This sandbox cannot reach Azure (no `az` CLI access, no tenant). Entra
  ID auth code is scaffolded against configuration placeholders
  (environment variables); an actual App Registration must be created in
  the real tenant by someone with Azure AD admin access.
