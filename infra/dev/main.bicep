// Sudani Business Sales Enablement Portal — Dev environment.
// Roadmap Stage 1 (docs/final-report.md Section 19) infra only: no
// Test/UAT/Prod, no AI/Search resources (Stage 3), no Redis (nothing
// consumes it yet), no Container Registry (no containerized pipeline
// yet). See infra/dev/README.md for what's deliberately deferred and why.
//
// Deploy into a pre-created resource group:
//   az deployment group create -g <rg> -f main.bicep -p main.parameters.dev.json

targetScope = 'resourceGroup'

@description('Short name prefix for all resources, e.g. sudbiz-dev.')
param namePrefix string = 'sudbiz-dev'

@description('Azure region for all resources.')
param location string = resourceGroup().location

@description('Object ID of the Entra ID user or group that administers the SQL server.')
param sqlAzureAdAdminObjectId string

@description('Display name (UPN or group name) of the SQL Azure AD admin.')
param sqlAzureAdAdminLogin string

@description('Contact email required by API Management (not customer-facing).')
param apimPublisherEmail string

@description('Publisher name shown in the APIM developer portal.')
param apimPublisherName string = 'Sudani Business'

@description('Entra ID tenant ID. Leave the all-zero placeholder until docs/entra-id-setup.md is completed — the app still deploys and runs, auth just won\'t validate real tokens.')
param aadTenantId string = '00000000-0000-0000-0000-000000000000'

@description('Entra ID App Registration (client) ID, shared by the frontend and backend per docs/entra-id-setup.md.')
param aadClientId string = '00000000-0000-0000-0000-000000000000'

@description('The backend API scope the frontend requests, e.g. api://<client-id>/access_as_user.')
param aadApiScope string = 'api://00000000-0000-0000-0000-000000000000/access_as_user'

@secure()
@description('Random secret for NextAuth session encryption (generate with: openssl rand -base64 32). Supply at deploy time — never commit a real value.')
param nextAuthSecret string

@description('Enforce JWT validation at the APIM gateway. Keep false until docs/entra-id-setup.md is done, otherwise every request is rejected before it reaches the backend.')
param enableJwtValidation bool = false

var tags = {
  workload: 'sudani-business-portal'
  environment: 'dev'
  stage: 'roadmap-stage-1-mvp'
}
var uniqueSuffix = uniqueString(resourceGroup().id)
var keyVaultName = 'kv-${namePrefix}-${uniqueSuffix}'
var sqlServerName = 'sql-${namePrefix}-${uniqueSuffix}'
var frontendAppName = 'app-${namePrefix}-web-${uniqueSuffix}'
var backendAppName = 'app-${namePrefix}-api-${uniqueSuffix}'
var apimName = 'apim-${namePrefix}-${uniqueSuffix}'

module monitoring 'modules/monitoring.bicep' = {
  name: 'monitoring'
  params: {
    namePrefix: namePrefix
    location: location
    tags: tags
  }
}

module keyVault 'modules/keyVault.bicep' = {
  name: 'keyVault'
  params: {
    name: keyVaultName
    location: location
    tags: tags
    logAnalyticsWorkspaceId: monitoring.outputs.logAnalyticsWorkspaceId
  }
}

module sql 'modules/sqlDatabase.bicep' = {
  name: 'sql'
  params: {
    serverName: sqlServerName
    databaseName: 'sudbiz'
    location: location
    tags: tags
    azureAdAdminObjectId: sqlAzureAdAdminObjectId
    azureAdAdminLogin: sqlAzureAdAdminLogin
  }
}

module appServicePlan 'modules/appServicePlan.bicep' = {
  name: 'appServicePlan'
  params: {
    name: 'asp-${namePrefix}'
    location: location
    tags: tags
  }
}

module backendApp 'modules/webApp.bicep' = {
  name: 'backendApp'
  params: {
    name: backendAppName
    location: location
    tags: tags
    appServicePlanId: appServicePlan.outputs.id
    linuxFxVersion: 'DOTNETCORE|8.0'
    appSettings: [
      { name: 'ASPNETCORE_ENVIRONMENT', value: 'Development' }
      { name: 'APPLICATIONINSIGHTS_CONNECTION_STRING', value: monitoring.outputs.appInsightsConnectionString }
      { name: 'AzureAd__Instance', value: environment().authentication.loginEndpoint }
      { name: 'AzureAd__TenantId', value: aadTenantId }
      { name: 'AzureAd__ClientId', value: aadClientId }
      {
        name: 'ConnectionStrings__DefaultConnection'
        value: 'Server=tcp:${sql.outputs.serverFqdn},1433;Database=${sql.outputs.databaseName};Authentication=Active Directory Managed Identity;'
      }
    ]
  }
}

module frontendApp 'modules/webApp.bicep' = {
  name: 'frontendApp'
  params: {
    name: frontendAppName
    location: location
    tags: tags
    appServicePlanId: appServicePlan.outputs.id
    linuxFxVersion: 'NODE|20-lts'
    appSettings: [
      { name: 'NEXTAUTH_URL', value: 'https://app-${namePrefix}-web-${uniqueSuffix}.azurewebsites.net' }
      { name: 'NEXTAUTH_SECRET', value: nextAuthSecret }
      { name: 'AZURE_AD_CLIENT_ID', value: aadClientId }
      { name: 'AZURE_AD_TENANT_ID', value: aadTenantId }
      { name: 'AZURE_AD_API_SCOPE', value: aadApiScope }
      // Set directly in Key Vault post-deploy (docs/entra-id-setup.md) —
      // never passed through a Bicep parameter. Resolves once the
      // secret exists and this app's identity has vault access (below).
      { name: 'AZURE_AD_CLIENT_SECRET', value: '@Microsoft.KeyVault(SecretUri=${keyVault.outputs.uri}secrets/AzureAdClientSecret/)' }
      // Points at the backend directly while APIM's JWT policy is still
      // off by default (main.bicep param enableJwtValidation) — switch
      // to the APIM gateway URl once that's turned on.
      { name: 'BACKEND_API_URL', value: 'https://${backendApp.outputs.defaultHostName}' }
      { name: 'APPLICATIONINSIGHTS_CONNECTION_STRING', value: monitoring.outputs.appInsightsConnectionString }
    ]
  }
}

resource keyVaultRef 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
  name: keyVaultName
}

// Lets the frontend resolve the AZURE_AD_CLIENT_SECRET Key Vault
// reference above. Backend doesn't need vault access yet — it validates
// tokens, it doesn't hold the confidential-client secret.
resource frontendKeyVaultAccess 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(keyVaultRef.id, frontendAppName, 'KeyVaultSecretsUser')
  scope: keyVaultRef
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalId: frontendApp.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}

module apim 'modules/apiManagement.bicep' = {
  name: 'apim'
  params: {
    name: apimName
    location: location
    tags: tags
    publisherEmail: apimPublisherEmail
    publisherName: apimPublisherName
    backendApiUrl: 'https://${backendApp.outputs.defaultHostName}'
    aadTenantId: aadTenantId
    aadClientId: aadClientId
    enableJwtValidation: enableJwtValidation
  }
}

output frontendUrl string = 'https://${frontendApp.outputs.defaultHostName}'
output backendUrl string = 'https://${backendApp.outputs.defaultHostName}'
output apimGatewayUrl string = apim.outputs.gatewayUrl
output keyVaultName string = keyVault.outputs.name
output sqlServerFqdn string = sql.outputs.serverFqdn
