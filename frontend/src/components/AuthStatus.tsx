"use client";

import { signIn, signOut, useSession } from "next-auth/react";

export function AuthStatus() {
  const { data: session, status } = useSession();

  if (status === "loading") {
    return <span className="text-sm text-zinc-500">Loading…</span>;
  }

  if (!session) {
    return (
      <button
        onClick={() => signIn("azure-ad")}
        className="rounded-md border border-black/[.08] px-3 py-1.5 text-sm font-medium text-black hover:bg-black/[.04] dark:border-white/[.145] dark:text-zinc-50 dark:hover:bg-white/[.06]"
      >
        Sign in
      </button>
    );
  }

  return (
    <div className="flex items-center gap-3 text-sm">
      <span className="text-zinc-600 dark:text-zinc-400">
        {session.user?.name}
        {session.roles.length > 0 && ` (${session.roles.join(", ")})`}
      </span>
      <button
        onClick={() => signOut()}
        className="rounded-md border border-black/[.08] px-3 py-1.5 font-medium text-black hover:bg-black/[.04] dark:border-white/[.145] dark:text-zinc-50 dark:hover:bg-white/[.06]"
      >
        Sign out
      </button>
    </div>
  );
}
