// Azure SQL (docs/final-report.md Section 5/6: transactional data).
// Azure AD-only authentication — no SQL login/password — consistent with
// Section 10's single-identity-backbone principle (no parallel identity
// store). App access is granted post-deploy by creating an Azure AD
// contained database user for the backend Web App's managed identity
// (see infra/dev/README.md — that step needs a live T-SQL connection and
// isn't expressible in Bicep).

@description('Globally-unique SQL logical server name.')
param serverName string

@description('Database name.')
param databaseName string

@description('Azure region.')
param location string

@description('Tags applied to the resources.')
param tags object

@description('Object ID of the Entra ID user or group that is the SQL server Azure AD admin.')
param azureAdAdminObjectId string

@description('Display name (UPN or group name) of the Azure AD admin, shown in the portal.')
param azureAdAdminLogin string

resource sqlServer 'Microsoft.Sql/servers@2023-08-01-preview' = {
  name: serverName
  location: location
  tags: tags
  properties: {
    administrators: {
      administratorType: 'ActiveDirectory'
      principalType: 'User'
      login: azureAdAdminLogin
      sid: azureAdAdminObjectId
      azureADOnlyAuthentication: true
    }
    minimalTlsVersion: '1.2'
    publicNetworkAccess: 'Enabled'
  }
}

// Dev-only convenience: lets Azure services (App Service, APIM) reach the
// server without a VNet. Tighten to private endpoints from Test/UAT on.
resource allowAzureServices 'Microsoft.Sql/servers/firewallRules@2023-08-01-preview' = {
  parent: sqlServer
  name: 'AllowAllWindowsAzureIps'
  properties: {
    startIpAddress: '0.0.0.0'
    endIpAddress: '0.0.0.0'
  }
}

resource database 'Microsoft.Sql/servers/databases@2023-08-01-preview' = {
  parent: sqlServer
  name: databaseName
  location: location
  tags: tags
  sku: {
    // Serverless Gen5, scales to zero when idle — cheapest option for a
    // Dev database that isn't hit continuously.
    name: 'GP_S_Gen5'
    tier: 'GeneralPurpose'
    family: 'Gen5'
    capacity: 1
  }
  properties: {
    autoPauseDelay: 60
    minCapacity: json('0.5')
  }
}

output serverName string = sqlServer.name
output serverFqdn string = sqlServer.properties.fullyQualifiedDomainName
output databaseName string = database.name
