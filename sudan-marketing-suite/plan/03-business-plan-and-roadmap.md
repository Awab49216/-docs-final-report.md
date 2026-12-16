# Business Plan & Roadmap — Digital Products and AI Services for Sudanese Marketing Managers

Prepared by the MicaMesh team (CEO, Head of Research, Market Analyst, CPO, Studio Lead, CFO). Date: 2026-12-16.
Status: **desk research only. Nothing has been tested with a real Sudanese buyer.** Every figure labelled ASSUMPTION must be validated (see Section 9). Sources and assumptions are in `research/01-market-research.md` and `research/02-sizing-pricing.md`.

---

## 1. Executive summary

**Opportunity.** Sudanese marketing managers work under war-time conditions: collapsed currency, power and internet cuts, no way to pay for Meta ads or software from inside Sudan, and almost no Arabic marketing tools built for Sudanese dialect and context. We found no Sudan-specific marketing software and no Arabic AI tool targeting Sudanese dialect (research file 01).

**Honest size.** This is a small market. Base-case TAM is about **$1.1M/year** (range $0.2M–$3.5M); a solo operator can realistically reach **$6k / $25k / $62k revenue in year one** (conservative / base / optimistic). It is a good, low-cost, fast-to-validate business — not a venture-scale one. Do not spend serious money before a pre-sale test passes.

**What to sell, in order.**
1. **Digital product bundle (sell first, week 2):** Arabic AI prompt pack, marketing plan toolkit, budget/ROI calculator (Excel), sector playbooks, 12-month content calendar. Most are built (Section 5).
2. **Micro-SaaS (build only after 30+ bundle sales):** a Sudanese-dialect AI content assistant on WhatsApp/Telegram, $5–26/month. Top-scoring opportunity (21/25, judgment score).
3. **Done-for-you services** (content packs, marketing plans) to fund the work and learn what customers value.
4. **NGO/UN marketer track** priced in USD at ~1.5–1.9× local prices — likely the best margin.

**Key risks.** Unproven willingness to pay; SDG down ~45% in 3.5 months; Bankak outages and fake payment screenshots; file sharing/piracy; free substitutes (ChatGPT, Canva); payment-processor and sanctions-screening limits; power and connectivity.

**Decisions needed from you (Board)** are listed in Section 10.

---

## 2. Customer: who we sell to

| Segment | Who | Pain | Pays in | Priority |
|---|---|---|---|---|
| A. NGO / UN / INGO marketers & comms staff (Port Sudan, Khartoum, diaspora) | Comms/visibility/donor-reporting officers | Donor reporting, visibility, multilingual content, speed | USD, can pay by card | **1 (highest margin)** |
| B. Corporate marketing managers | Telecom, banks/fintech, FMCG/retail, real estate, education, health/pharma | Content volume, budget justification, cheap channels (WhatsApp-first) | USD via diaspora/partner or Bankak | **2** |
| C. Agencies & freelancers | Small agencies, social-media managers | Speed, templates, proving ROI | Bankak / transfers | 3 (price-sensitive, volume) |
| D. Diaspora SMEs serving Sudan | Cairo, Dubai, Jeddah, Kampala businesses | Reaching Sudanese customers | Card | 4 |

Segment sizes are assumptions (ASSUMPTION A1–A2: 3k–15k resident marketers; 1.5k–8k diaspora/NGO). Validate with LinkedIn/Facebook group counts.

---

## 3. Product line

### 3.1 Digital products (low cost to build, sell immediately)
| # | Product | Format | Status | Local price | Diaspora/NGO |
|---|---|---|---|---|---|
| 1 | Arabic AI Prompt Pack (120 prompts, sector variants, Sudanese-dialect notes) | PDF/Markdown, WhatsApp-friendly | Content agent writing (`products/01`) | $6 | $9 |
| 2 | Marketing Plan Toolkit (12-section plan, 90-day launch, KPI sheet, briefs, low-budget playbook) | Doc templates | In progress (`products/02`) | $18 | $29 |
| 3 | Sector Playbooks (banks/fintech, telecom, FMCG/retail, real estate, education, health, NGOs) | Docs | In progress (`products/03`) | $14 each | $22 |
| 4 | 12-Month Content Calendar (Sudanese & Islamic dates; lunar dates approximate) | Doc/sheet | In progress (`products/04`) | in bundle | in bundle |
| 5 | **Campaign Budget & ROI Calculator** (Arabic RTL, SDG/USD cell, scenarios) | Excel | **Built and verified** (`products/05`) | $10 | $15 |
| 6 | **Offline Marketer's Toolbox** (post generator, WhatsApp builder, brief builder, ROI check) | One HTML file, works offline | **Built and verified** (`products/06`) | in bundle / free lead magnet | — |
| B | **Bundle** (1+2+5 + 2 playbooks) | | | $35 | $55 |
| T | **Team licence** (5 seats) | | | $89 | $139 |

Prices are USD-anchored; show SDG as "pay at today's rate", refreshed weekly (assumed 11,000 SDG/USD, unverified). **Prices are proposals, not approved.**

### 3.2 Micro-SaaS (phase 2)
**Name (working):** Sudanese Content Assistant. WhatsApp/Telegram bot plus light web page: generates posts, ad copy and customer replies in MSA or Sudanese-dialect tone, with a saved brand voice.
- Starter $5/mo (60 generations) · Pro $11/mo or $99/yr (400, brand voice) · Team $26/mo (3 users).
- Variable cost ASSUMPTION $0.8–3.0/user/month (unverified — check LLM and WhatsApp fees).
- Build stack suggestion: a small serverless backend, WhatsApp/Telegram bot API, an LLM API; low-data responses; works when connectivity returns after outages (queue and retry).
- **Gate:** build only after the digital bundle reaches 30+ paid sales and 10+ users ask for ongoing use.

### 3.3 Services (cash-flow bridge)
Monthly content pack (20 posts + calendar) $120 · marketing plan $90 · audit $60 (diaspora/NGO ~2×). Limited slots; deliver with AI plus human review.

### 3.4 Other ideas from research (parked)
NGO visibility/donor-reporting toolkit (strong, score 20 — promote to product #7 if NGO demand shows), WhatsApp CRM setup, marketing academy, returnee/reconstruction market briefs, crisis comms playbook, managed ads service (needs legal/compliance review first).

---

## 4. Go-to-market

**Positioning:** "Marketing tools built for Sudan's reality — Arabic, WhatsApp-first, works offline, priced for you." Never exploit the conflict in messaging; keep a respectful tone.

**Channels (low cost, where Sudanese marketers already are):**
1. **WhatsApp** — communities and groups (only with consent; no spam), a WhatsApp Business catalogue, a broadcast list for opt-in subscribers.
2. **Facebook groups** for Sudanese marketers/entrepreneurs; **LinkedIn** for NGO/corporate/diaspora; **TikTok/Instagram** short tips.
3. **Free lead magnet:** the offline toolbox HTML and 10 free prompts → capture WhatsApp opt-ins.
4. **Partnerships:** agencies, university marketing departments, NGO communications networks, Sudanese diaspora business groups (Cairo, Dubai, Jeddah).
5. **Referral:** 20% commission or a free product per 3 referrals (needs Board approval).

**Offer path:** free toolbox → $6 prompt pack → $35 bundle → $11/mo assistant → services.

**Payments (needs Board decisions and a legal check):**
- Inside Sudan: **Bankak / bank transfer** with unique reference code and manual confirmation. Verify real credits in the bank app, not screenshots (fake screenshots are a known risk).
- Diaspora/NGO: card or invoice via a **company registered outside Sudan** (e.g. UAE/Egypt) using a merchant-of-record or Stripe-class processor; Lemon Squeezy/Gumroad probably cannot pay out to a seller resident in Sudan (unverified — confirm current terms). PayPal does not work in Sudan.
- Push annual prepaid plans and convert SDG to USD the same day.
- Screen B2B customers against sanctions lists; named-party sanctions remain even though broad US sanctions were lifted (research file 01; legal confirmation required).

---

## 5. Operations: what is built vs. next

| Asset | Where | State |
|---|---|---|
| Market research (41 sources) | `research/01-market-research.md` | Done, desk research |
| Sizing, pricing, unit economics | `research/02-sizing-pricing.md` | Done, assumptions flagged |
| Prompt pack | `products/01-ai-prompt-pack-ar.md` | Written by content agent — needs Arabic review |
| Marketing plan toolkit, playbooks, calendar | `products/02–04` | Being written |
| ROI calculator (xlsx) | `products/05-campaign-budget-roi-calculator.xlsx` | Built, formulas verified, example numbers only |
| Offline toolbox (html) | `products/06-offline-marketing-toolbox.html` | Built, tested, no JS errors |

**Before any product is sold (quality gate):** native-Arabic/Sudanese review of every text; remove unsupported claims; confirm no copied third-party content; add licence terms; add a disclaimer that figures are examples.

---

## 6. Financials (from research file 02; all ASSUMPTION-based)

| 12-month scenario | Conservative | Base | Optimistic |
|---|---|---|---|
| Revenue | $6.3k | $24.6k | $61.7k |
| Cumulative profit before build cost and labour | $0.6k | $10.5k | $33.7k |
| Operating break-even month | 5 | 3 | 2 |
| Paying SaaS subs, month 12 | 40 | 180 | 450 |
| SaaS MRR, month 12 | $300 | $1.6k | $4.5k |

- Contribution margin: digital orders ~84% after fees and FX loss; SaaS Pro ~71%.
- Build cost ASSUMPTION $1.5k (range $0.8k–$2.5k); fixed run cost ~$300/month ($200–500).
- Conservative case does **not** recover build cost in 12 months; the LTV:CAC of ~10 is optimistic because CAC and churn are untested.
- Use `products/05` to rerun your own channel and ROI numbers.

---

## 7. Roadmap

### Phase 0 — Validate (weeks 1–3, budget ≈ $0–150)
- Board approves pricing, payment route, and brand name (Section 10).
- 15–20 buyer interviews: telecom, banks, FMCG, SMEs, NGOs, agencies (Customer-discovery skill; interview guide to be written).
- Landing page + WhatsApp waitlist + **pre-sale test**: three price points, 30+ people each; success = ≥30 paid pre-orders at ≥$6, or ≥10 at $18.
- Free lead magnet: offline toolbox + 10 free prompts.
- Native-Arabic review of all texts; legal/sanctions check for payments.

### Phase 1 — Launch digital products (weeks 3–8)
- Publish the bundle on a simple store page; deliver via WhatsApp/Telegram/Drive link (low data).
- Target: 100 buyers, $1.5k–2.5k revenue; collect testimonials (real only, with permission).
- Weekly price refresh in SDG; track conversion in a simple sheet.
- Start the NGO/diaspora track on LinkedIn.

### Phase 2 — Services + SaaS MVP (months 3–5)
- Sell 3–5 done-for-you content packs for cash and learning.
- Build the WhatsApp/Telegram content assistant MVP (2–3 weeks) using the prompt library as the core; closed beta with 20 users.
- Add dialect-quality tests (evaluation set of 100 Sudanese-style requests).

### Phase 3 — Scale what works (months 6–12)
- Launch paid SaaS tiers; annual plans; team licences to agencies and NGOs.
- Add sector playbook #7 (NGO donor-reporting) and an Academy if demand shows.
- Target base case: 180 subs, $1.6k MRR, $25k annual revenue.

### Kill / pivot criteria
- Pre-sale test fails (under 10 pre-orders at lowest price) → pivot to services/NGO track only.
- Payment collection rate under 70% of orders → switch to prepaid + manual confirmation only.
- Free tools (ChatGPT, Canva) capture the need → focus on sector knowledge and templates, not generic generation.

---

## 8. Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Low willingness to pay | High | High | Pre-sale test; low entry price; free lead magnet |
| SDG volatility | High | Medium | USD pricing, same-day conversion, weekly updates |
| Bankak outages / fake screenshots | High | Medium | Verify in bank app; alternate transfer methods; reference codes |
| Piracy / sharing | High | Low–Medium | Team licence; value in updates and the bot; watermark names |
| Free substitutes | High | Medium | Sudan-specific context, dialect, sector depth |
| Sanctions / payment-processor limits | Medium | High | Offshore entity, legal check, screening — **needs counsel** |
| Power and connectivity | High | Medium | Offline files, light data, queued delivery |
| Content quality or cultural missteps | Medium | High | Native review, QA gate, sensitive-topic guidelines |
| Single-founder capacity | Medium | Medium | Automate delivery; limit service slots |

---

## 9. What is not verified (do before relying on this plan)
1. Whether Sudan-resident buyers will pay $6–35 (pre-sale test).
2. Marketer headcount and budgets (no source found).
3. Platform fee rates and LLM/WhatsApp per-user costs (from memory).
4. Which merchant-of-record or processor accepts your entity and buyers; sanctions position.
5. Meta ad billing from Sudan; current Facebook/TikTok reach (DataReportal was blocked in this session).
6. Exchange rate (~11,000/USD mid-Nov 2026 was reported but unconfirmed).
7. Arabic and Sudanese-dialect quality of all content (human native review).

## 10. Board decisions needed
1. Approve the **price ladder** (or adjust).
2. Approve the **payment route**: Bankak/transfer for local buyers; which entity and processor for USD buyers; get legal advice.
3. Approve running the **pre-sale test** (small spend, outreach to groups).
4. Choose the **brand name** and domain.
5. Approve **publishing** any content under your name.
6. Decide whether to **hire/contract a native Sudanese reviewer** (recommended).
