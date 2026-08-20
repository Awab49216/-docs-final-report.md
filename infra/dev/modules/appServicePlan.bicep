@description('App Service Plan name.')
param name string

@description('Azure region.')
param location string

@description('Tags applied to the resource.')
param tags object

// B1 is the cheapest tier with always-on and custom domain support;
// right-sized for a Dev environment shared by both web apps.
resource plan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: name
  location: location
  tags: tags
  sku: {
    name: 'B1'
    tier: 'Basic'
  }
  kind: 'linux'
  properties: {
    reserved: true
  }
}

output id string = plan.id
