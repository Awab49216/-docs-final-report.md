import type { NextAuthOptions } from "next-auth";
import AzureADProvider from "next-auth/providers/azure-ad";

// The backend API exposes itself as a scope on the same Entra ID App
// Registration used here (docs/entra-id-setup.md), e.g.
// "api://<client-id>/access_as_user". Requesting it at sign-in gets us
// an access token the backend's Microsoft.Identity.Web middleware can
// validate, so the frontend can call protected backend endpoints.
const apiScope = process.env.AZURE_AD_API_SCOPE;
const scope = ["openid", "profile", "email", "offline_access", apiScope]
  .filter(Boolean)
  .join(" ");

export const authOptions: NextAuthOptions = {
  providers: [
    AzureADProvider({
      clientId: process.env.AZURE_AD_CLIENT_ID ?? "",
      clientSecret: process.env.AZURE_AD_CLIENT_SECRET ?? "",
      tenantId: process.env.AZURE_AD_TENANT_ID,
      authorization: { params: { scope } },
    }),
  ],
  callbacks: {
    async jwt({ token, account, profile }) {
      if (account) {
        // Entra ID issues assigned App Roles in the "roles" claim of the
        // ID token (docs/final-report.md Section 10).
        const roles = (profile as { roles?: string[] } | undefined)?.roles;
        token.roles = roles ?? [];
        token.accessToken = account.access_token;
      }
      return token;
    },
    async session({ session, token }) {
      session.roles = token.roles ?? [];
      session.accessToken = token.accessToken;
      return session;
    },
  },
};
