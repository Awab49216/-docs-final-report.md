@description('Globally-unique Web App name (becomes <name>.azurewebsites.net).')
param name string

@description('Azure region.')
param location string

@description('Tags applied to the resource.')
param tags object

@description('Resource ID of the App Service Plan to run on.')
param appServicePlanId string

@description('Linux runtime stack, e.g. NODE|20-lts or DOTNETCORE|8.0.')
param linuxFxVersion string

@description('App settings as an array of {name, value} objects.')
param appSettings array = []

resource webApp 'Microsoft.Web/sites@2023-12-01' = {
  name: name
  location: location
  tags: tags
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    serverFarmId: appServicePlanId
    httpsOnly: true
    siteConfig: {
      linuxFxVersion: linuxFxVersion
      alwaysOn: true
      ftpsState: 'Disabled'
      minTlsVersion: '1.2'
      appSettings: appSettings
    }
  }
}

output id string = webApp.id
output name string = webApp.name
output principalId string = webApp.identity.principalId
output defaultHostName string = webApp.properties.defaultHostName
