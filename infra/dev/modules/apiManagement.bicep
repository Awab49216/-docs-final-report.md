// Azure API Management gateway (docs/final-report.md Section 5: "Central
// RBAC enforcement point"). Consumption tier for Dev — cheapest, no idle
// cost, fine for pilot-scale traffic; revisit tier for Test/UAT/Prod.

@description('Globally-unique APIM service name.')
param name string

@description('Azure region.')
param location string

@description('Tags applied to the resource.')
param tags object

@description('Email address of the API publisher (required by APIM, not customer-facing yet).')
param publisherEmail string

@description('Publisher name shown in the developer portal.')
param publisherName string

@description('Base URL of the backend API this gateway fronts.')
param backendApiUrl string

@description('Entra ID tenant ID, used for the validate-jwt policy. Leave the Dev placeholder until docs/entra-id-setup.md is completed.')
param aadTenantId string

@description('Entra ID App Registration (client) ID — expected token audience.')
param aadClientId string

@description('Set false to skip JWT validation at the gateway while Entra ID isn\'t configured yet. The backend still enforces auth independently either way (defense in depth, Section 10).')
param enableJwtValidation bool = false

resource apim 'Microsoft.ApiManagement/service@2023-09-01-preview' = {
  name: name
  location: location
  tags: tags
  sku: {
    name: 'Consumption'
    capacity: 0
  }
  properties: {
    publisherEmail: publisherEmail
    publisherName: publisherName
  }
}

resource api 'Microsoft.ApiManagement/service/apis@2023-09-01-preview' = {
  parent: apim
  name: 'sudani-business-api'
  properties: {
    displayName: 'Sudani Business Portal API'
    path: 'api'
    protocols: ['https']
    serviceUrl: backendApiUrl
    subscriptionRequired: false
  }
}

var loginEndpoint = environment().authentication.loginEndpoint
var jwtValidationSnippet = enableJwtValidation
  ? '\n    <validate-jwt header-name="Authorization" failed-validation-httpcode="401" require-scheme="Bearer">\n      <openid-config url="${loginEndpoint}${aadTenantId}/v2.0/.well-known/openid-configuration" />\n      <audiences>\n        <audience>${aadClientId}</audience>\n      </audiences>\n    </validate-jwt>'
  : ''

resource apiPolicy 'Microsoft.ApiManagement/service/apis/policies@2023-09-01-preview' = {
  parent: api
  name: 'policy'
  properties: {
    format: 'xml'
    value: '<policies>\n  <inbound>\n    <base />${jwtValidationSnippet}\n  </inbound>\n  <backend>\n    <base />\n  </backend>\n  <outbound>\n    <base />\n  </outbound>\n  <on-error>\n    <base />\n  </on-error>\n</policies>'
  }
}

output gatewayUrl string = apim.properties.gatewayUrl
