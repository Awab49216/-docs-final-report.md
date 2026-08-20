import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // The repo has one CLAUDE.md at the root (see ../CLAUDE.md) — don't let
  // Next.js generate a second, conflicting one inside frontend/.
  agentRules: false,
};

export default nextConfig;
