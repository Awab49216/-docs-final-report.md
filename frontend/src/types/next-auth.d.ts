import "next-auth";
import "next-auth/jwt";

declare module "next-auth" {
  interface Session {
    roles: string[];
    accessToken?: string;
  }
}

declare module "next-auth/jwt" {
  interface JWT {
    roles?: string[];
    accessToken?: string;
  }
}
