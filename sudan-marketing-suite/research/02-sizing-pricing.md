# 02 - Market Sizing, Pricing and Unit Economics (Sudan marketing managers)
Author: Market Analyst | Date: 2026-12-16 | Status: draft for Head of Research review
Rule: sourced facts are tagged [S#]; everything else is ASSUMPTION (A#) with low/base/high. No number below is a measured Sudan marketer count - none exists in the sources found.

## 1. Sourced facts (what we actually know)
- Internet users 14.6M (Jan 2025); 3.68M social identities (Jan 2025), 6.06M (Oct 2025), 9.85M (Oct 2026). Series changes reference dates and method, so treat as direction only (growing) [S1].
- Parallel-market SDG: ~565/USD pre-war (Apr 2023); >6,000 early Aug 2026; ~8,400 Sept 2026; ~11,000 mid-Nov 2026. Official bank rates ~3,750-4,200 in Sept [S2]. Roughly -45% in about 3.5 months.
- Bankak (Bank of Khartoum): >10M subscribers, repeated outages in Sept 2026; merchants sometimes refuse payments when notifications fail; cash-out commissions up to 25% reported in RSF areas [S3].
- Wages: legal minimum 12,000 SDG (~$1-2); average teacher ~128,000 SDG (~$20/mo); family-of-5 living cost ~3.4M SDG/mo (~$300); inflation >41% (Jul 2026) [S4]. Salary aggregator figures conflict and are discarded.
- USD anchors: Canva Pro ~$14.99/mo or $119.99/yr; ChatGPT Plus $20/mo. No Sudan-specific prices found; Canva geo-prices roughly $4-$20/mo across regions [S5]. Hootsuite not searched - not claimed.
- Not found: marketer headcount, marketer salaries, company counts, marketing budgets, Arabic tool price benchmarks. Everything on those is assumption.

## 2. Assumptions table
| ID | Assumption | Low | Base | High | Basis / how to verify |
|---|---|---|---|---|---|
| A1 | Sudan-resident marketing/comms/social-media decision-makers and practitioners (telecom, banks, retail/FMCG, NGOs, agencies, freelancers) | 3,000 | 8,000 | 15,000 | Shrunk by war/displacement; verify via LinkedIn/Facebook group counts, Sudanese Chamber/telecom contacts |
| A2 | Diaspora + NGO/UN-based Sudanese-focused marketers/comms staff | 1,500 | 4,000 | 8,000 | Verify via LinkedIn search, NGO directories (ReliefWeb) |
| A3 | Annual potential spend per buyer (digital products + tools) | $50 | $90 | $150 | Willingness-to-pay unknown; test via pre-sale |
| A4 | SAM share (online, Arabic-first, can pay digitally, reachable via WhatsApp/Facebook/LinkedIn) | 25% | 35% | 45% | Connectivity/payment friction (S3) |
| A5 | SDG per USD for price display | 8,400 | 11,000 | 14,000 | S2; will drift - refresh monthly |
| A6 | Marketing manager monthly income (Sudan, formal sector) | $60 | $150 | $400 | Pure assumption; teacher at ~$20 (S4) is the floor |
| A7 | Card/platform fee for diaspora sales (Gumroad/Lemon Squeezy/Paddle class) | 5%+$0.30 | 8%+$0.40 | 10%+$0.50 | From memory, NOT verified this session - check current fee pages |
| A8 | FX/lag/cash-out loss on local SDG receipts (convert same day) | 8% | 10% | 12% | Derived from S2 volatility and S3 commissions |
| A9 | LLM + messaging variable cost per paying SaaS user/month | $0.8 | $1.5 | $3.0 | Unverified; depends on model and WhatsApp conversation fees - check |
| A10 | One-off build/content cost excl. founder labour | $800 | $1,500 | $2,500 | Tools, design, domain, WhatsApp number, test devices |
| A11 | Monthly fixed run cost | $200 | $300 | $500 | Hosting, tools, connectivity/power backup |

## 3. TAM / SAM / SOM (bottom-up)
Buyers = (A1 + A2); USD = buyers x A3.

| Layer | Low | Base | High |
|---|---|---|---|
| TAM buyers (Sudan + diaspora/NGO) | 4,500 | 12,000 | 23,000 |
| TAM USD / year | $0.23M | $1.08M | $3.45M |
| SAM buyers (x A4) | 1,125 | 4,200 | 10,350 |
| SAM USD / year | $56k | $378k | $1.55M |
| SOM 12-month revenue (scenario model s5) | $6.3k | $24.6k | $61.7k |
| SOM unique buyers (approx.) | ~160 | ~350 | ~900 |
| SOM as % of SAM buyers | ~3-4% | ~8% | ~9% (optimistic is aggressive) |

Read: this is a small market. Base TAM is about $1M/yr; a solo operator can reasonably capture tens of thousands of dollars, not millions, in year one. Diaspora/NGO buyers are about one third of buyers but likely more than half of revenue because they can pay in USD at higher price points.

## 4. Price ladder (USD-anchored)
Rate used: 1 USD = 11,000 SDG (A5). SDG is volatile (S2: ~45% fall in 3.5 months), so: list in USD, show SDG as an indicative "pay at today's rate" figure, recalculated weekly, and never hold SDG balances. Rounding in SDG to nearest 1,000.

| Product | Local (Sudan-resident) USD | SDG equiv. | Diaspora/NGO USD | Notes |
|---|---|---|---|---|
| Prompt pack (100 Arabic prompts, WhatsApp-ready) | $6 | 66,000 | $9 | Entry/lead product |
| Calculator xlsx (ROI, budget, CPM/CPA, break-even) | $10 | 110,000 | $15 | Works offline |
| Marketing plan toolkit (templates, calendar, KPI sheet) | $18 | 198,000 | $29 | Core product |
| Sector playbook (each: telecom/banking, retail/FMCG, NGO, health/edu, real estate) | $14 | 154,000 | $22 | Upsell |
| Bundle (prompts + calculator + toolkit + 2 playbooks) | $35 | 385,000 | $55 | vs ~$66 separate (~45% off) |
| Team licence (5 seats, all digital products) | $89 | 979,000 | $139 | Agencies, NGO teams |
| Micro-SaaS Starter (WhatsApp/web AI content assistant, 60 gens/mo) | $5/mo | 55,000 | $8/mo | |
| Micro-SaaS Pro (400 gens, brand voice, Arabic dialect) | $11/mo ($99/yr) | 121,000 | $19/mo | Annual = 2 months free |
| Micro-SaaS Team (3 users, shared brand kit) | $26/mo | 286,000 | $39/mo | |
| Done-for-you: monthly content pack (20 posts + calendar) | $120 | 1.32M | $250 | Limited slots |
| Done-for-you: marketing plan / audit | $90 / $60 | 990k / 660k | $180 / $120 | Fixed scope |

Anchoring logic: Canva Pro $14.99 and ChatGPT Plus $20 (S5) are the reference prices in buyers' heads; Pro at $11 sits below both while being Arabic- and Sudan-context specific. Local price floor is set around 3-8% of an assumed $150/month income (A6) for the bundle - a stretch, so lead with $6-$10 entries and an annual-prepay discount. Price is the least validated lever: run a pre-sale test (three price points, 30+ people each) before locking.

Payment options: Bankak/bank transfer (manual confirmation with screenshot plus reference code; expect outage days), mobile top-up (note it is a known workaround but carries the highest margin loss - check legality and operator terms before offering; do not assume it is available), diaspora payer (a relative abroad pays by card on a platform - "pay for a colleague" link), card via Gumroad/Lemon Squeezy for NGO and diaspora buyers. Board-gated: final price list, payment-provider choice and any local-bank arrangements need approval before publication.

## 5. Unit economics and 12-month scenarios
Model mechanics (all inputs are assumptions; script reproducible on request): digital orders ramp linearly to the month-12 rate; SaaS paying subs ramp linearly to target with monthly churn; services start month 3; fees = 5% platform blend + FX/lag (A8) + $0.30 per digital order; SaaS variable cost $1.50/sub (A9); services cost 35% (freelance help). Founder labour and the one-off build cost A10 are excluded from monthly profit and shown separately.

| Input | Conservative | Base | Optimistic |
|---|---|---|---|
| Digital orders/mo at month 12 | 25 | 60 | 120 |
| Digital AOV | $20 | $26 | $30 |
| SaaS paying subs month 12 | 40 | 180 | 450 |
| SaaS ARPU/mo | $7.5 | $9 | $10 |
| SaaS monthly churn | 12% | 8% | 6% |
| Services projects/mo (from M3) x price | 1 x $110 | 3 x $130 | 6 x $150 |
| CAC digital / SaaS | $4 / $12 | $3 / $9 | $2.5 / $7 |
| Fees + FX loss (of revenue) | 17% | 15% | 13% |
| Fixed cost/mo | $200 | $300 | $500 |

| Output (12 months) | Conservative | Base | Optimistic |
|---|---|---|---|
| Revenue | $6.3k | $24.6k | $61.7k |
| Cumulative operating profit (pre build cost, pre labour) | $0.6k | $10.5k | $33.7k |
| Less one-off build cost (A10 base $1.5k) | about -$0.9k | $9.0k | $32.2k |
| Month-12 revenue / profit | $0.9k / $0.26k | $3.6k / $1.9k | $9.0k / $5.6k |
| SaaS MRR month 12 | $300 | $1,620 | $4,500 |
| Operating break-even month | 5 | 3 | 2 |
| Payback of build cost | beyond month 12 | ~month 6-7 (approx.) | ~month 4 (approx.) |

Per-unit (base): digital order of $26 -> platform/FX ~15% ($3.9) + $0.30 -> contribution ~ $21.8 (84%); CAC $3 -> CAC payback immediate on first order. SaaS Pro $11: fees/FX 15% ($1.65) + variable $1.50 -> contribution ~$7.85 (71%); at CAC $9 and 8% churn (lifetime ~12.5 months) LTV contribution ~ $98 -> LTV:CAC ~ 10 (optimistic because CAC and churn are untested). Services: ~65% margin before founder time; capacity-limited, best used as a cash bridge and research vehicle.

Sensitivity: a 20-point rise in FX/lag loss on local sales cuts base profit by roughly $3-4k; SaaS churn doubling to 16% cuts base month-12 subs from 180 to ~130 at the same acquisition effort. Revenue dependence on a few diaspora/NGO buyers is likely: segment sales by payer type from day one.

## 6. Risks
1. Demand risk: no sourced evidence that Sudanese marketers pay for Arabic tools; WTP is assumed. Mitigation: pre-sale landing page and 20 buyer interviews before building the SaaS.
2. FX: SDG lost ~45% in 3.5 months (S2). Mitigation: USD pricing, same-day conversion, weekly SDG refresh, no SDG holdings.
3. Payments: Bankak outages and merchant refusals (S3); chargebacks or fake screenshots. Mitigation: bank-reference codes, manual verification, deliver after confirmed credit.
4. Connectivity and power: users and our own ops go offline; SaaS needs a lightweight WhatsApp path and downloadable fallback.
5. Piracy/sharing of digital files: likely high. Mitigation: low prices, watermarking, SaaS and services as the recurring value.
6. Competition and substitutes: free ChatGPT/Canva/Meta tools with Arabic ability; free Telegram/WhatsApp template groups. Differentiator must be Sudan context (sectors, dialect, local platforms, price).
7. Compliance: sanctions/payment-provider restrictions on Sudan, and platform eligibility (some providers may not pay out to or sell to Sudan). Unverified - needs legal check; board-gated.
8. Data gaps: A1-A2 swing TAM about 5x. Resolve first.
9. Safety/political: content tied to a conflict environment; brand and moderation risk for AI-generated content.

## 7. Next actions (owner)
- Head of Research: approve assumptions A1-A6; commission a LinkedIn/Facebook headcount count to narrow A1-A2 (Market Analyst can run).
- Market Analyst: run pre-sale price test design; re-pull FX weekly; verify A7/A9 against current vendor pricing pages.
- Board approval (Founder): final prices, payment channels, publication.

## Sources
- [S1] DataReportal Digital 2025/2026/2027 Sudan: https://datareportal.com/reports/digital-2025-sudan ; https://datareportal.com/reports/digital-2026-sudan ; https://datareportal.com/reports/digital-2027-sudan
- [S2] SDG rates: https://allafrica.com/stories/202609180001.html ; https://sudantribune.com/article/321272 ; https://www.riotimesonline.com/sudan-pound-slides-8800-dollar-october-2026/ (search-snippet level; rounding is ours)
- [S3] Bankak: https://allafrica.com/stories/202609110006.html ; https://www.okayafrica.com/sudan-online-banking-digital-payments-amid-currency-crisis-war/ ; https://cgap.org/node/8741
- [S4] Wages/inflation: https://www.aljazeera.com/features/2026/10/28/sudan-war-and-inflation-leave-families-struggling-in-khartoum ; https://www.aljazeera.com/features/2026/9/24/collapsing-currency-and-inflation-leave-families-struggling-in-sudan
- [S5] Prices: https://vpncentral.com/?p=235812 ; https://evertry.co/blog/canva-pro-pricing-african-currencies/ ; https://help.openai.com/en/articles/6950777
Caveat: web-search snippets only, pages not individually fetched; search-result date headers were inconsistent, so re-verify before external use.
