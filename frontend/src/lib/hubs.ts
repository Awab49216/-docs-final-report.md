export type HubId = "discover" | "sell";

export interface Hub {
  id: HubId;
  name: string;
  href: string;
  description: string;
}

// Stage 1 (MVP) ships only these two hubs of the five-hub IA in the
// final report (Section 7). Support, Learn, and Account are later stages
// — see CLAUDE.md before adding to this list.
export const hubs: Hub[] = [
  {
    id: "discover",
    name: "Discover",
    href: "/discover",
    description:
      "Browse products, services, and FAQs to research what Sudani Business offers.",
  },
  {
    id: "sell",
    name: "Sell",
    href: "/sell",
    description:
      "Sales tools and content to support active deals and customer conversations.",
  },
];
