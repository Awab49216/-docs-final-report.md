import Link from "next/link";
import { hubs } from "@/lib/hubs";

export default function Home() {
  return (
    <div className="flex flex-1 flex-col items-center bg-zinc-50 font-sans dark:bg-black">
      <main className="flex w-full max-w-3xl flex-1 flex-col gap-10 px-6 py-20 sm:px-10">
        <header className="flex flex-col gap-2">
          <p className="text-sm font-medium uppercase tracking-wide text-zinc-500 dark:text-zinc-400">
            Sudani Business
          </p>
          <h1 className="text-3xl font-semibold tracking-tight text-black dark:text-zinc-50">
            Sales Enablement Portal
          </h1>
          <p className="max-w-xl text-base text-zinc-600 dark:text-zinc-400">
            Internal portal for Sales and CX. Roadmap Stage 1 (MVP): Discover
            and Sell hubs, keyword search, Entra ID sign-in.
          </p>
        </header>

        <nav aria-label="Hubs" className="grid gap-4 sm:grid-cols-2">
          {hubs.map((hub) => (
            <Link
              key={hub.id}
              href={hub.href}
              className="flex flex-col gap-2 rounded-lg border border-black/[.08] p-6 transition-colors hover:border-black/[.16] hover:bg-black/[.02] dark:border-white/[.145] dark:hover:border-white/[.25] dark:hover:bg-white/[.03]"
            >
              <span className="text-lg font-semibold text-black dark:text-zinc-50">
                {hub.name}
              </span>
              <span className="text-sm text-zinc-600 dark:text-zinc-400">
                {hub.description}
              </span>
            </Link>
          ))}
        </nav>
      </main>
    </div>
  );
}
