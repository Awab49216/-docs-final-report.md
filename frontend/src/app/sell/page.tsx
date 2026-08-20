import Link from "next/link";
import { getServerSession } from "next-auth";
import { authOptions } from "@/lib/auth";
import { callBackend } from "@/lib/backendApi";

export const metadata = {
  title: "Sell — Sudani Business",
};

interface SalesOnlyResponse {
  message: string;
}

export default async function SellPage() {
  const session = await getServerSession(authOptions);
  const allowed =
    session?.roles.includes("SalesRep") || session?.roles.includes("PortalAdmin");

  return (
    <div className="flex flex-1 flex-col items-center bg-zinc-50 font-sans dark:bg-black">
      <main className="flex w-full max-w-3xl flex-1 flex-col gap-6 px-6 py-20 sm:px-10">
        <Link
          href="/"
          className="text-sm text-zinc-500 hover:text-zinc-700 dark:text-zinc-400 dark:hover:text-zinc-200"
        >
          ← Home
        </Link>
        <h1 className="text-2xl font-semibold tracking-tight text-black dark:text-zinc-50">
          Sell
        </h1>

        {!allowed ? (
          <p className="max-w-xl text-base text-zinc-600 dark:text-zinc-400">
            Access denied. The Sell hub requires the <code>SalesRep</code> or{" "}
            <code>PortalAdmin</code> Entra ID App Role. Your account has:{" "}
            {session?.roles.length ? session.roles.join(", ") : "no roles assigned"}
            .
          </p>
        ) : (
          <>
            <p className="max-w-xl text-base text-zinc-600 dark:text-zinc-400">
              Sales-facing content and tools will land here. Placeholder for
              Roadmap Stage 1.
            </p>
            <BackendRoleCheck accessToken={session?.accessToken} />
          </>
        )}
      </main>
    </div>
  );
}

async function BackendRoleCheck({ accessToken }: { accessToken?: string }) {
  const result = await callBackend<SalesOnlyResponse>(
    "/api/auth/sales-only",
    accessToken,
  );

  return (
    <div className="rounded-lg border border-black/[.08] p-4 text-sm dark:border-white/[.145]">
      <p className="font-medium text-black dark:text-zinc-50">
        Backend role check (GET /api/auth/sales-only)
      </p>
      {result.ok ? (
        <p className="text-zinc-600 dark:text-zinc-400">{result.data?.message}</p>
      ) : (
        <p className="text-zinc-600 dark:text-zinc-400">
          {result.status === 0
            ? `Backend unreachable: ${result.error}`
            : `Backend responded ${result.status}: ${result.error}`}
        </p>
      )}
    </div>
  );
}
