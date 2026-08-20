# Entra ID setup (Stage 1, Dev)

The frontend and backend auth code is scaffolded and testable (unauthenticated
paths, 401s), but nothing in this sandbox can create real Entra ID objects —
no Azure/tenant access. Someone with Entra ID admin rights on the Sudani
tenant needs to do the following before sign-in actually works end-to-end.

## 1. Confirm the tenant

The final report (Section 2.1) assumes Sudani already operates Entra ID for
internal identity but flags this as unconfirmed. Confirm before proceeding.

## 2. Register one app for both frontend and backend (Stage 1)

Stage 1 uses a single App Registration exposed as an API and consumed by the
frontend as a confidential client — simplest option for MVP; revisit if a
split becomes necessary.

1. Entra admin center → **App registrations** → **New registration**.
   - Name: `Sudani Business Portal (Dev)`.
   - Supported account types: single tenant.
   - Redirect URI (Web): `http://localhost:3000/api/auth/callback/azure-ad`.
2. **Certificates & secrets** → new client secret. This becomes
   `AZURE_AD_CLIENT_SECRET` (frontend `.env.local` — never commit it).
3. **Expose an API**:
   - Set the Application ID URI (default `api://<client-id>` is fine).
   - Add a scope named `access_as_user`, admin+user consent, enabled.
4. **API permissions** → add the `access_as_user` scope from this same app
   (delegated) → grant admin consent.
5. **App roles** (this is the Section 10 role model — Stage 1 only needs
   two): **Manifest** or **App roles** blade → add:
   ```json
   {
     "allowedMemberTypes": ["User"],
     "displayName": "Sales Rep",
     "id": "<new GUID>",
     "isEnabled": true,
     "value": "SalesRep"
   },
   {
     "allowedMemberTypes": ["User"],
     "displayName": "Portal Admin",
     "id": "<new GUID>",
     "isEnabled": true,
     "value": "PortalAdmin"
   }
   ```
6. **Enterprise applications** → find this app → **Users and groups** →
   assign pilot users to the `Sales Rep` and/or `Portal Admin` roles. A user
   with no role assigned can still sign in (middleware allows any
   authenticated user through) but fails both role checks.

## 3. Configuration values to fill in

Frontend (`frontend/.env.local`, copy from `.env.example`):

```
AZURE_AD_CLIENT_ID=<Application (client) ID>
AZURE_AD_CLIENT_SECRET=<the secret from step 2>
AZURE_AD_TENANT_ID=<Directory (tenant) ID>
AZURE_AD_API_SCOPE=api://<Application (client) ID>/access_as_user
NEXTAUTH_SECRET=<openssl rand -base64 32>
```

Backend (`backend/src/SudaniBusiness.Api`, via User Secrets locally —
`dotnet user-secrets set "AzureAd:ClientId" "..."` etc. — never commit real
values to `appsettings.json`):

```
AzureAd:TenantId=<Directory (tenant) ID>
AzureAd:ClientId=<same Application (client) ID>
```

`appsettings.Development.json` ships with placeholder all-zero GUIDs purely
so `dotnet run` starts without crashing before real values are set — sign-in
will not actually validate until they're replaced.

## What's already wired without this

- Backend: `GET /api/health` is anonymous; every other endpoint requires a
  valid Entra ID-issued bearer token (`[Authorize]` fallback policy); the
  `SalesRep` / `PortalAdmin` policies check the App Roles above.
- Frontend: every page except `/api/auth/*`, `/api/health`, and static
  assets requires a signed-in session (`middleware.ts`); `/sell` additionally
  requires the `SalesRep` or `PortalAdmin` role and demonstrates the backend
  call end-to-end.
