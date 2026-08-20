import Link from "next/link";
import { getServerSession } from "next-auth";
import { authOptions } from "@/lib/auth";

export const metadata = {
  title: "Discover — Sudani Business",
};

export default async function DiscoverPage() {
  const session = await getServerSession(authOptions);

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
          Discover
        </h1>
        <p className="max-w-xl text-base text-zinc-600 dark:text-zinc-400">
          Products, Services, and FAQs content will land here once the
          content model and CMS are wired up. Placeholder for Roadmap
          Stage 1.
        </p>
        <p className="text-sm text-zinc-500 dark:text-zinc-500">
          Signed in as {session?.user?.name}. Open to any authenticated
          internal user — no extra role required for Discover.
        </p>
      </main>
    </div>
  );
}
