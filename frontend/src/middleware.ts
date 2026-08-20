import withAuth from "next-auth/middleware";
import type { NextFetchEvent, NextRequest } from "next/server";

// Wrapped (rather than re-exported directly) because Next.js 16's build
// analysis doesn't detect `export { default } from "next-auth/middleware"`
// as a function export. Next 16 also warns that the "middleware" file
// convention is deprecated in favor of "proxy" — next-auth v4's withAuth
// helper targets "middleware"; revisit when next-auth documents the
// "proxy" convention.

const authMiddleware = withAuth({});

export default function middleware(req: NextRequest, event: NextFetchEvent) {
  return authMiddleware(req as never, event as never);
}

// Stage 1 is internal users only (docs/final-report.md Section 10) — every
// page requires an Entra ID session except NextAuth's own routes, the
// health check, and static assets.
export const config = {
  matcher: ["/((?!api/auth|api/health|_next/static|_next/image|favicon.ico).*)"],
};
