# Infra — Dev environment

Bicep templates for the Dev environment only (Roadmap Stage 1). Test, UAT,
and Prod come later, per `CLAUDE.md`.

## What this provisions

| Resource | Purpose |
|---|---|
| Log Analytics + Application Insights | Centralized logging/monitoring (final-report.md Section 9) |
| Key Vault (RBAC-authorized) | Secrets — nothing is written into it by this template; see below |
| Azure SQL (serverless, Azure AD-only auth) | Transactional data (Section 5/6) |
| App Service Plan (Linux, B1) + two Web Apps | Frontend (Node) and backend (.NET 8) hosting |
| API Management (Consumption tier) | Gateway in front of the backend (Section 5) |

## Deliberately not provisioned yet

- **Redis** — in the tech stack (Section 6) but nothing in Stage 1 uses it
  (NextAuth runs JWT sessions, no server-side session store needed yet).
  Add when something actually needs it.
- **Container Registry** — no containerized CI/CD pipeline exists yet;
  these Web Apps deploy from code directly. Add when the pipeline needs it.
- **Azure AI Search / Azure OpenAI** — Stage 3 (AI Enablement), not MVP.
- **Entra External ID / customer tier** — Stage 2.
- **The Entra ID App Registration itself** — not an ARM/Bicep resource in
  the usual sense; created manually per `docs/entra-id-setup.md`.

## Prerequisites

1. A resource group:
   ```bash
   az group create --name rg-sudbiz-dev --location <region>
   ```
2. An Entra ID user or group to be the SQL Azure AD admin (object ID +
   display name/UPN) — the SQL server is Azure AD-only auth, no SQL
   password, consistent with the report's single-identity-backbone
   principle (Section 10).
3. Fill in `main.parameters.dev.json` (`sqlAzureAdAdminObjectId`,
   `sqlAzureAdAdminLogin`, `apimPublisherEmail`) — don't commit real
   values if they're sensitive in your org; override via `--parameters`
   instead if so.

## Deploy

```bash
az deployment group create \
  --resource-group rg-sudbiz-dev \
  --template-file main.bicep \
  --parameters main.parameters.dev.json \
  --parameters nextAuthSecret="$(openssl rand -base64 32)"
```

`nextAuthSecret` is `@secure()` and has no default — pass it at deploy
time (e.g. from a pipeline secret variable), never commit it.

## After deploying

1. **Entra ID**: complete `docs/entra-id-setup.md`, then set the real
   `AzureAd:TenantId` / `AzureAd:ClientId` values via
   `az deployment group create` re-run (or `az webapp config appsettings
   set`) — the template ships with all-zero placeholder GUIDs so it
   deploys before Entra ID is configured.
2. **Frontend's client secret**: set it directly in Key Vault, never
   through Bicep parameters:
   ```bash
   az keyvault secret set --vault-name <kv-name> \
     --name AzureAdClientSecret --value "<the secret from Entra ID>"
   ```
   The frontend Web App already has `Key Vault Secrets User` on the vault
   and an `AZURE_AD_CLIENT_SECRET` app setting referencing this secret by
   URI — it resolves once the secret exists.
3. **SQL access for the backend**: the backend Web App's managed identity
   needs a contained database user. Bicep can't run T-SQL, so do this
   once, connected as the Azure AD admin (e.g. via `sqlcmd` or the portal
   query editor) against the `sudbiz` database:
   ```sql
   CREATE USER [app-sudbiz-dev-api-<suffix>] FROM EXTERNAL PROVIDER;
   ALTER ROLE db_datareader ADD MEMBER [app-sudbiz-dev-api-<suffix>];
   ALTER ROLE db_datawriter ADD MEMBER [app-sudbiz-dev-api-<suffix>];
   ```
   (Substitute the actual backend Web App name from the deployment
   output.)
4. **APIM JWT validation** is off by default (`enableJwtValidation` in
   `apiManagement.bicep`) so the gateway doesn't reject everything before
   Entra ID is configured. Flip it on once step 1 is done — the backend
   enforces auth independently regardless (defense in depth, Section 10).
