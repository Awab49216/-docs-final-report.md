# 04 - Outcome-as-a-Service Portfolio (Sudan)

Owner: CPO (MicaMesh) | Date: 2026-12-16 | Status: **PROPOSAL, desk work only. Not tested with a Sudanese buyer.**
Builds on `plan/03-business-plan-and-roadmap.md`, `research/01-market-research.md` and `research/02-sizing-pricing.md`. Facts from those files are cited as [R01 S#] or [R02 S#]. New sources are listed at the end as [N#]. Anything not sourced is labelled **ASSUMPTION**.
**All prices in this file are PROPOSED, not final.** The Board decides prices before go-live (Board instruction: build in USD, announce in SDG, collect via Bankak).

---

## 0. Exchange-rate cell and cost assumptions (used in every table)

| Cell | Value | Status |
|---|---|---|
| **R** = SDG per 1 USD | **11,000** | ASSUMPTION A5 from R02 (mid-Nov 2026 parallel rate, unverified). Refresh weekly. SDG price = USD x R, rounded to nearest 1,000. |
| Human reviewer cost | $6 per hour | ASSUMPTION. A contract bilingual Sudanese reviewer. Not benchmarked. Local wages are very low (teacher about $20/month [R02 S4]), so the real rate could be lower; check with 3 candidates. |
| AI and tool cost | $1-10 per output | ASSUMPTION. LLM calls plus a share of design-tool and Drive subscriptions. Not checked against current vendor price pages. |
| Fees and FX loss, local SDG payment | 15% | From R02 base case (5% blend + 10% FX/lag, A8). |
| Fees, USD card or invoice | 8% | ASSUMPTION A7 base from R02, unverified. |
| Founder time | Not costed in money | Shown in hours for capacity (Section 4), same rule as R02. |

Margin = (price - unit cost - fees) / price. Unit cost = reviewer hours x $6 + AI/tools.

---

## 1. The concept, simply

**Old way (SaaS / digital product):** "Here is a tool. You learn it, you do the work."
**New way (outcome-as-a-service):** "Tell us what you need. We send you the finished thing. You pay for the finished thing."

The customer does not buy access to software. They buy a **unit of finished work**: 20 posts ready to publish, one donor report, one price list in two currencies, 25 researched export buyers. Behind the scenes, AI agents do most of the drafting and a human reviewer checks every unit before it leaves. The customer never sees the tool.

The wider software market is moving in this direction. BCG and others report that AI agents are pushing vendors away from per-seat pricing toward pricing on usage and outcomes [N1][N2]. Zendesk and Salesforce now charge for some AI agent work per resolved case [N3][N4]. a16z describes AI turning service businesses into scalable software businesses [N5]. Adoption is still early: Gartner is quoted saying only 19% of services buyers use outcome-based deals today [N3]. Measuring the "outcome" is the main difficulty, so hybrid models (a fixed fee plus a result fee) are expected to dominate for now [N3][N6].

### Why it fits Sudan

| Sudan condition | Why "we do it for you" fits better than "here is a tool" |
|---|---|
| Thin teams. SMEs halved their permanent workforce; one marketer does everything [R01 S6] | They lack time to learn a tool. They have time to approve a finished post. |
| Uneven digital skills (ASSUMPTION; no skills survey found) | Approving work in WhatsApp needs no new skill. |
| Power cuts of 6-24 hours in Khartoum, longer in Port Sudan [R01 S11]; intermittent internet [R01 S21] | A dashboard fails when the power is off. A PDF or WhatsApp message that arrives while you are offline is waiting when power returns. Our production can run outside Sudan. |
| No usable international cards; PayPal unavailable [R01 S24] | The customer pays us once, locally, via Bankak. We pay for the AI and design tools abroad. They avoid the card problem entirely. |
| Trust deficit, fake payment screenshots, Bankak outages [R01 S27] | Paying for a visible output after seeing a free sample is easier to trust than a subscription to an unknown app. |
| SDG fell about 45% in 3.5 months [R02 S2] | Short output-by-output deals can be repriced each week. Annual software contracts cannot. |
| Piracy of digital files (R02 risk 5) | A finished, client-specific output is not worth pirating. It is made for one brand. |

### Honest counter-arguments

1. **It does not scale like software.** Every unit needs human review time. Margin and volume are capped by reviewer hours (Section 4). This is a services business with AI leverage, not a SaaS business.
2. **We cannot control sales results.** A client may judge "20 posts" by the sales they produce. Pay-per-result offers (O7, O9) carry disputes about what counts as a result. Industry sources report the same measurement problem [N6].
3. **Local labour is cheap.** A Sudanese freelancer or a junior employee may cost less than our retainers. Khamsat freelancers already sell marketing services [R01 S26]. Our edge must be speed, consistency, bilingual quality and reliability during outages, not price.
4. **Trust cuts both ways.** Buyers may prefer a freelancer they know personally. A remote AI company may look less trustworthy, not more, until there are real testimonials.
5. **Content risk is ours.** When we deliver finished content, we own the mistakes: cultural missteps, wrong prices, sensitive conflict topics. The quality gate is mandatory, not optional.
6. **Client data.** Some offers touch customer phone lists and business data. We need a data rule (Section 5.5) before launch.
7. **Willingness to pay is still unproven**, exactly as in plan 03. This portfolio changes the format of what we sell, not the need to run a pre-sale test.

**Verdict:** the model fits Sudan's constraints better than self-serve SaaS, and it uses the assets we already built. It must stay narrow at launch (5 offers), run on samples and deposits, and be measured per output.

---

## 2. The portfolio: 12 output offers

Segments: **MM** = corporate marketing managers; **NGO** = NGO/UN comms staff; **AG** = agencies/freelancers; **RT** = retail shops and traders; **AGR** = agriculture (input dealers, cooperatives, exporters); **SME** = small businesses in general.
Delivery channels: WhatsApp (default), PDF, Google Drive link, phone-friendly images. Every output passes the QA gate (Section 4.3) before delivery.
SLA days are **working days, counted from receipt of complete inputs**. The clock pauses during a power or internet outage that either side reports in the job thread (Section 5.4).

### Summary table (prices PROPOSED, R = 11,000)

| # | Offer (output unit) | Main buyers | Pricing model | Local price USD (SDG at R) | USD/NGO/diaspora price | Unit cost (ASSUMPTION) | Margin local / USD |
|---|---|---|---|---|---|---|---|
| O1 | **Ready-to-Post Pack**: 20 Arabic (or AR/EN) posts with designed images and a 4-week schedule | MM, SME, RT, AG | Per output; retainer of 2 packs/month at $110 | $60 (660,000) | $120 | $26 | 42% / 70% |
| O2 | **WhatsApp Broadcast Desk**: 4 broadcasts/month + reply library of 30 answers, updated monthly | RT, SME, clinics, schools | Monthly retainer of outputs | $45/mo (495,000) | $90/mo | $19 | 43% / 71% |
| O3 | **Two-Currency Price List**: weekly refreshed price list (up to 60 items) in SDG and USD, as image, PDF and WhatsApp text | RT, wholesalers, pharmacies, AGR dealers | Weekly subscription; or single refresh | $25/mo (275,000); single $8 (88,000) | $40/mo | $13 now, $4 once automated | 33% now, 69% automated |
| O4 | **Catalogue in 48 Hours**: product catalogue for up to 50 items, AR/EN names and descriptions, cleaned photos, PDF + WhatsApp Business catalogue text | RT, SME, AGR | Per output | $60 (660,000) | $100 | $26 | 42% / 66% |
| O5 | **Donor Visibility Report**: 8-12 page bilingual visibility/communications report for one project period, plus 5 social posts from it | NGO | Per output (invoice in USD) | n/a | $300 (3,300,000 shown) | $27 + 2 founder hours | - / 83% |
| O6 | **Monthly Marketing Report for Management**: 4-6 page Arabic PDF from the client's page insights, with 3 recommendations | MM, AG | Monthly retainer | $40/mo (440,000) | $80/mo | $13 | 53% / 76% |
| O7 | **Export Buyer-Outreach Pack** (gum arabic, sesame, hibiscus, groundnut, livestock): bilingual product sheet, 25 researched importer contacts, 3-step email/WhatsApp sequence for the client to send | AGR exporters, cooperatives | Hybrid: fixed fee + success fee per qualified buyer reply | $250 (2,750,000) + $100 (1,100,000) per qualified reply, max 5 | same, USD | $46 + 3 founder hours | 74% on the fixed fee |
| O8 | **Agri Season Voice-Note Campaign**: 10 Sudanese-Arabic voice notes + 10 posters + WhatsApp send plan for one planting season | AGR input dealers, seed/vet firms, NGO livelihoods programmes | Per output (per season) | $120 (1,320,000) | $220 | $47 | 46% / 71% |
| O9 | **Qualified Leads**: WhatsApp lead capture, AI asks 3 qualifying questions, human verifies, client gets a daily lead sheet | Real estate, schools, clinics, solar sellers | Pay per qualified lead + setup | $50 setup (550,000) + $4 per lead (44,000), range $2-8 ASSUMPTION | same, USD | $20 setup; $0.55 per lead | 45% setup / 71% per lead |
| O10 | **Seasonal Campaign-in-a-Box** (Ramadan, Eid, back-to-school, harvest): concept, 30 posts, 5 short-video scripts, WhatsApp series, offer mechanics, budget sheet | MM, RT, SME, AG | Per output | $150 (1,650,000) | $350 | $52 + 3 founder hours | 50% / 77% |
| O11 | **Company Profile and Tender Pack**: bilingual 8-page company profile, 1-page capability statement, past-work table (client facts only) | SME suppliers bidding to NGOs, UN agencies and corporates | Per output | $120 (1,320,000) | $200 | $32 | 58% / 76% |
| O12 | **Reopen Kit**: "we are back" pack for reopening businesses: WhatsApp Business profile text, Facebook page copy, simple wordmark, 10 launch posts, 1 reopening broadcast, price-list template | SME, RT returning to Khartoum and other cities | Per output | $55 (605,000) | $90 | $27 | 36% / 62% |

Margin arithmetic, example O1 local: $60 - $26 cost - $9 fees (15%) = $25, which is 42%. Example O5: $300 - $27 - $24 fees (8%) = $249, which is 83%. All others use the same formula.

### Offer cards

Each card lists: production method (AI + human QA), turnaround, delivery, SLA, guarantee, cost basis and notes. "Reviewer" = contract Sudanese bilingual reviewer. "Founder QA" = final sign-off.

**O1 Ready-to-Post Pack**
- Intake: 10-question WhatsApp form (brand, offer, audience, dialect: MSA or Sudanese, 3 example posts they like, banned topics), logo, 5-10 photos.
- Production: AI drafts 30 posts from the prompt library (products/01) and the sector playbook (products/03); reviewer selects and edits 20, fixes dialect, checks facts against the brief; images made from our template set; founder QA samples 5 of 20.
- Turnaround: 3 working days. Delivery: one Drive folder + WhatsApp zip of images + text in a single message per post (easy copy-paste).
- SLA: 95% of packs on time (internal target, ASSUMPTION).
- Guarantee: any post that breaks the brief is redone free within 2 days. If more than 6 of 20 posts are still rejected after one redo, the client gets a refund for the rejected posts (pro rata).
- Cost basis: reviewer 4 h ($24) + AI/design $2.

**O2 WhatsApp Broadcast Desk**
- We write and schedule the content; **the client sends from their own WhatsApp Business account to their own opted-in list**. We do not hold their customer numbers (Section 5.5). We do not do bulk outreach in our name (Board-gated).
- Production: AI drafts 4 broadcasts and updates the reply library from questions the client forwards; reviewer edits; founder QA spot-checks.
- Turnaround: broadcasts delivered every Sunday for the week. Reply library updated within 2 days of new questions.
- Guarantee: a missed weekly broadcast is credited (one free week).
- Cost: reviewer 3 h/month + AI $1.

**O3 Two-Currency Price List**
- Client sends the price changes (voice note, photo of the list, or spreadsheet). We apply that week's rate cell R (or the client's own rate), produce the list in SDG and USD, branded image + PDF + WhatsApp text.
- Production: the ROI/budget spreadsheet logic (products/05) and a template; reviewer checks every price line against the client's input. **Price accuracy is checked line by line; this is the highest-risk offer for errors.**
- Turnaround: same day if inputs arrive by 12:00 Sudan time; next morning otherwise.
- Guarantee: any price error we introduce is fixed within 4 hours and that week is free.
- Cost: reviewer 2 h/month now. After a template script is built (Section 4.5) it should drop to about 0.5 h/month (ASSUMPTION).
- Note: we never set prices or advise on pricing; the client owns the numbers and the exchange rate used.

**O4 Catalogue in 48 Hours**
- Client sends product photos and a list (voice notes accepted). AI writes names and short descriptions in Arabic and English, removes photo backgrounds, builds a PDF catalogue and the text for WhatsApp Business catalogue entries.
- Turnaround: 2 working days for up to 50 items. Extra items in blocks of 25 (price to be set).
- Guarantee: two revision rounds included; if the final catalogue is not accepted, 50% refund.
- Cost: reviewer 4 h + tools $2.

**O5 Donor Visibility Report**
- Inputs: the NGO's activity data, field notes, photos with consent records, donor visibility rules (logos, wording).
- Production: AI structures the draft in the donor's required format; reviewer checks every number against the client's data; founder QA reads in full. **We never add figures that are not in the client's data, and we never write beneficiary stories without the client's consent record.**
- Turnaround: 5 working days. Delivery: editable DOCX + PDF in a Drive folder; 5 social posts in WhatsApp.
- Payment: USD invoice, net 15 days after delivery, purchase order required. Sanctions screening of the organisation before work starts (R01, Section 3).
- Guarantee: unlimited corrections of factual errors we introduced; two rounds of style changes.
- Cost: reviewer 4 h + AI $3; founder 2 h.

**O6 Monthly Marketing Report for Management**
- Client sends screenshots or exports of page insights (Facebook, Instagram, TikTok, WhatsApp Business stats). AI extracts the numbers; reviewer verifies every figure against the screenshot; AI writes an Arabic summary and 3 recommendations; reviewer edits.
- Turnaround: 3 working days after month-end inputs. Delivery: PDF, phone-readable.
- Guarantee: any number that does not match the client's source is fixed the same day.
- Cost: reviewer 2 h + AI $1.

**O7 Export Buyer-Outreach Pack** (later; see Section 3)
- Products: gum arabic, sesame, hibiscus (karkadeh), groundnut, livestock. Sudan's main foreign-trade port is Port Sudan; European firms are reported as the largest buyers of raw gum arabic [N7]. Gum arabic production and exports have been badly disrupted by the war [N8], and media report that parts of the gum arabic trade are linked to armed groups [N9].
- **Due diligence is mandatory:** the exporter must show where the product comes from; we screen exporter and buyers against sanctions lists; we refuse jobs we cannot verify. Legal review needed before launch (Board-gated).
- Production: AI drafts a bilingual product sheet from the client's specs and certificates (no invented specs); researcher builds 25 importer contacts from public sources (trade directories, company websites), each with the source link; AI drafts a 3-step sequence; **the client sends it from their own email/WhatsApp.**
- Success fee: $100 per "qualified reply", defined as an importer who asks for a quote, samples or a call, shown by a forwarded email or message. Cap 5 per pack.
- Turnaround: 7 working days.
- Guarantee: any contact whose email bounces or whose company is closed is replaced free.
- Cost: researcher/reviewer 6 h + data tools $10; founder 3 h.

**O8 Agri Season Voice-Note Campaign** (later; timed to seasons)
- Voice notes because many rural buyers prefer listening over reading (ASSUMPTION, check in interviews). Script by AI, edited by reviewer for Sudanese dialect; **recorded by a human voice artist** because the quality of Sudanese-dialect text-to-speech is not verified.
- Content: what to buy, when to plant, where the dealer is, how to pay. No agronomic advice beyond what the client's own technical staff approve.
- Seasons (general knowledge, verify locally): rainy-season sowing roughly June-July; winter season (for example wheat in Gezira) roughly November onward.
- Turnaround: 5 working days. Delivery: audio files and posters in WhatsApp, plus a send calendar.
- Cost: reviewer 5 h + voice artist $15 (ASSUMPTION) + AI $2.

**O9 Qualified Leads** (later)
- Client funds and runs ads from their own account, or uses organic posts; we provide the click-to-WhatsApp flow, the AI qualification script (budget, location, timing) and human verification of each lead.
- "Qualified lead" = a real person who answered all 3 questions within the client's criteria and agreed to be contacted. Disputed leads are reviewed within 48 h; rejected leads are not charged.
- **We do not buy ads on the client's behalf.** "We run and pay for your ads" is Board-gated in plan 03 for FX, platform-terms and AML reasons.
- Cost per lead: AI $0.05 + 5 reviewer minutes ($0.50).

**O10 Seasonal Campaign-in-a-Box**
- Built on the 12-month calendar (products/04) and the budget calculator (products/05).
- **Timing matters:** Ramadan 1448 is expected to begin around 8 February 2027 (astronomical estimate; depends on moon sighting). Campaigns must be sold and delivered in January 2027. This is the reason O10 is a launch offer.
- Turnaround: 7 working days. Delivery: Drive folder + WhatsApp summary.
- Guarantee: two revision rounds; any piece that breaks the brief is redone free.
- Cost: reviewer 8 h + tools $4; founder 3 h.

**O11 Company Profile and Tender Pack**
- For SMEs that want to sell to NGOs, UN agencies and corporates (security, logistics, printing, catering, construction suppliers).
- **We write only what the client can prove**; every claim in the past-work table needs a client-supplied document or reference. No invented certificates, clients or figures.
- Turnaround: 4 working days. Delivery: DOCX + PDF.
- Cost: reviewer 5 h + AI $2.

**O12 Reopen Kit**
- UNDP found that 71% of closed businesses intend to reopen within a year [R01 S7], and people are returning to Khartoum [R01 S4][R01 S12]. Reopening businesses need to tell customers they are back.
- Turnaround: 3 working days. Delivery: WhatsApp + Drive.
- Lowest margin offer (36% local). Its job is to be the entry point to O1, O2 and O3.
- Cost: reviewer 4 h + tools $3.

---

## 3. Launch now vs later

Score = (Revenue potential x Confidence) / Effort. Each factor is scored 1-5 by CPO judgment (not measured data). Effort includes build work, review hours per unit and legal risk.

| Rank | Offer | Revenue | Confidence | Effort | Score | Decision | Reason |
|---|---|---|---|---|---|---|---|
| 1 | O1 Ready-to-Post Pack | 4 | 4 | 2 | **8.0** | **Launch now** | Uses built assets; needed in every sector; easy to sample |
| 2 | O5 Donor Visibility Report | 4 | 3 | 2 | **6.0** | **Launch now** | Highest price, USD buyers, clean payment path (R01 #3) |
| 3 | O3 Two-Currency Price List | 3 | 2 | 1 | **6.0** | **Launch now** | Direct answer to the SDG collapse; recurring; very low effort |
| 4 | O10 Seasonal Campaign-in-a-Box | 4 | 4 | 3 | **5.3** | **Launch now** (Ramadan deadline) | Ramadan expected about 8 Feb 2027 |
| 5 | O4 Catalogue in 48 Hours | 3 | 3 | 2 | **4.5** | **Launch now** | Same retail buyer and intake as O3; natural bundle |
| 6 | O2 WhatsApp Broadcast Desk | 3 | 3 | 2 | 4.5 | Month 2 | Needs data-handling rule first |
| 6 | O6 Management Report | 3 | 3 | 2 | 4.5 | Month 2 | Upsell to O1 corporate clients |
| 6 | O11 Company Profile and Tender Pack | 3 | 3 | 2 | 4.5 | Month 2 | Test with NGO supplier networks |
| 6 | O12 Reopen Kit | 3 | 3 | 2 | 4.5 | Month 2 | Feeder; low margin |
| 10 | O8 Agri Voice-Note Campaign | 3 | 2 | 3 | 2.0 | Pilot April-May 2027 | Sell before June sowing; need voice artist |
| 10 | O7 Export Buyer-Outreach | 4 | 2 | 4 | 2.0 | After legal review | Supply-chain and sanctions due diligence |
| 12 | O9 Qualified Leads | 4 | 1 | 4 | 1.0 | Month 6+ | Depends on ad payment, which is unverified in Sudan (R01 Section 2) |

Ties at 4.5: O4 goes first because it shares intake, buyer and delivery with O3.

---

## 4. Delivery operating model

### 4.1 Intake
- One WhatsApp number for orders (WhatsApp Business), with quick-reply buttons: "Order", "Send inputs", "Approve", "Request change".
- One intake form per offer (Google Form, plus a WhatsApp text version for slow connections). Every form asks: business name, sector, city, offer, language/dialect, deadline, inputs checklist, banned topics, consent to use their materials.
- Each job gets a **job ID** (for example `O1-0007`). The job ID is also the **payment reference** for Bankak (Section 5.2).

### 4.2 Work queue
- A single Google Sheet (later, the internal engine in Section 6) with one row per job: job ID, offer, client, status (`Intake incomplete` / `Paid deposit` / `In production` / `In QA` / `Delivered` / `Accepted` / `Revision` / `Closed`), due date, reviewer, QA result, payment status.
- Rule: **no production starts until the deposit is confirmed in the bank app** (except the free sample).
- Outage log column: who reported an outage, when, how long. Used to pause the SLA clock honestly.

### 4.3 QA gate (applies `quality-gate` to every output)
Each output must pass all of these before delivery:
1. **Accuracy:** every number, price, date and claim matches the client's inputs or a source. Nothing invented.
2. **Language:** Arabic checked by a native Sudanese reviewer; dialect matches the brief; English checked when used.
3. **Fit:** matches the brief and the offer's output unit (for example exactly 20 posts, not 18).
4. **Sensitivity:** no conflict exploitation, no political, ethnic or religious risk, no unverified health or agronomic claims.
5. **Rights:** images are the client's, licensed, or made by us; no copied third-party content.
6. **Function:** links open, files open on a phone, image sizes are right for WhatsApp/Facebook.
Result is PASS or FAIL. FAIL goes back to production with numbered defects. Founder QA does a full read for O5, O7, O10, O11 and a sample check for the rest.

### 4.4 Roles and capacity for a solo founder

| Role | Who | Does |
|---|---|---|
| Founder / final QA / sales | Founder | Sells, final sign-off, client escalations, payment verification |
| Production agents | MicaMesh AI agents | Drafts, image generation, extraction from screenshots, formatting |
| Reviewer 1 (Arabic, Sudanese dialect) | Contract, part-time, 20 h/week (ASSUMPTION; Board decision 6 in plan 03) | Edits, checks numbers, first-pass QA |
| Reviewer 2 (English / NGO formats) | Contract, on demand, from month 2 | O5, O7, O11 |
| Voice artist | Per job, from O8 pilot | Records voice notes |

**Capacity example (ASSUMPTION, illustrative, not a forecast):** Reviewer 1 has 80 h/month; founder gives 40 h/month to QA (the rest to selling and admin).

| Monthly mix | Units | Reviewer h | Founder QA h | Revenue (PROPOSED prices) |
|---|---|---|---|---|
| O1 (4 local, 2 corporate) | 6 | 24 | 3 | $480 |
| O3 subscriptions | 10 | 20 | 2.5 | $250 |
| O4 | 3 | 12 | 1.5 | $180 |
| O5 | 2 | 8 | 4 | $600 |
| O10 | 2 (local) | 16 | 6 | $300 |
| **Total** | | **80** | **17** | **$1,810** |

Costs in this example: reviewer $480 + AI/tools about $40 + fees about $230 (15% of $1,210 local, 8% of $600 USD) = about $750. Contribution about **$1,060/month (59%)** before fixed costs and founder labour. **One reviewer caps the business at roughly this level.** Growth needs a second reviewer or automation that cuts reviewer hours per unit.

Hard limits at launch: maximum 8 O1 packs, 2 O5 reports and 3 O10 campaigns open at once. Further orders go to a waitlist with a start date.

### 4.5 Automation roadmap (to raise margin, not to remove the human check)
1. **Month 1:** prompt templates per offer (from products/01 and 03); fixed image templates; intake forms; job sheet.
2. **Month 2:** price-list generator script (O3): paste prices, enter R, get image + PDF + text. Target reviewer time 0.5 h/month per client.
3. **Month 3:** screenshot-to-table extraction for O6; automatic checks for item counts, missing fields and number mismatches before human QA.
4. **Month 4-5:** the internal production engine (Section 6): queue, brand-voice memory per client, auto-delivery to WhatsApp/Drive, QA checklist recorded per job.
5. **Month 6+:** dialect evaluation set (100 Sudanese-style requests, already planned in plan 03 Phase 2) to measure AI first-pass quality; reduce reviewer edits only where the evaluation shows it is safe.

---

## 5. Risk and trust design

### 5.1 Pay after sample
- Every new client gets a **free sample** before paying: 3 posts (O1), one page (O4, O5, O11), one price list (O3), one broadcast (O2), one campaign concept (O10).
- Samples are watermarked "sample" until paid. One free sample per business (checked by phone number and business name).

### 5.2 Deposits via Bankak (escrow-like, not a real escrow)
Bankak has no escrow function that we know of. We make a simple, written promise instead:
- **50% deposit** to start, **50% on delivery**, before the final unwatermarked files are released.
- Payment reference = job ID. We confirm the credit **inside the bank app**, never from a screenshot [R01 S27].
- **Refund promise:** if we miss the SLA by more than 3 working days (excluding logged outages), the client chooses: full refund of the deposit, or the job free.
- **Prepaid credit wallet** for retainers (O1 retainer, O2, O3, O6): the client prepays a month; unused outputs are refundable or carried forward one month. Refunds are paid at the SDG amount received (the client does not carry our FX gain or loss).
- NGOs and corporates paying in USD: invoice with purchase order, payment after delivery (net 15). Lower fraud risk, higher price.
- The payment route, the receiving account and the refund policy are **Board-gated** (plan 03, decision 2).

### 5.3 Proof of delivery
- Each delivery message states: job ID, offer, number of units, version number and a Drive link with a timestamp.
- The client replies "Approve" or "Change". **If there is no reply in 72 hours, the job counts as accepted** (stated in the order terms).
- The job sheet stores the delivery timestamp and the client reply, so disputes can be checked.

### 5.4 Outages
- The SLA clock pauses when either side logs an outage in the job thread. The client is told the new date in the same message.
- All deliverables are small enough to download on a weak connection (target under 10 MB per WhatsApp message, ASSUMPTION).
- Our production runs where power and internet are stable; we do not depend on the client being online during production.

### 5.5 Data and content rules
- We never hold or upload client customer phone lists for broadcasts (O2, O8). The client sends from their account to their opted-in contacts.
- Client materials are stored in one Drive folder per client, shared only with the reviewer on the job, deleted 90 days after the job closes unless the client asks otherwise (ASSUMPTION; needs a privacy note, Legal).
- Sanctions screening for every NGO, corporate and exporter client before work starts.

### 5.6 Fraud and abuse checks
| Risk | Control |
|---|---|
| Fake payment screenshot | Confirm the credit in the bank app; reference = job ID; no final files before confirmed credit |
| Free-sample farming | One sample per business; samples watermarked |
| "Not what I asked" after use | Approve/Change reply; 72-hour auto-accept; versioned delivery |
| Disputed success fee (O7, O9) | Written definition of a qualified reply or lead; client must forward the evidence; 48-hour review |
| Request for harmful or false content (fake reviews, invented donor figures, political propaganda) | Refuse; log; no refund needed because no work was started |

---

## 6. Digital products as lead magnets, micro-SaaS as the production engine

### 6.1 Existing products become the front door

| Existing asset | New role | Leads to |
|---|---|---|
| products/06 Offline Toolbox (HTML) | Free download for a WhatsApp opt-in | O1 sample, O12 |
| products/01 Prompt Pack: 10 free prompts | Free; full pack stays at a low price | "We can do this for you": O1 |
| products/05 Budget/ROI Calculator | Free "SDG/USD price check" sheet | O3, O10 |
| products/04 12-Month Calendar | Free Ramadan/Eid page in December-January | O10 |
| products/03 Sector Playbooks | Paid, low price; the fee is credited against the first output order (Board decision) | O1, O6, O11 |
| products/02 Plan Toolkit | Paid; plus an "or we fill it in for you" option | O10, later a plan output |

Rule: every free asset ends with one clear call to action, "Send 'sample' on WhatsApp to get 3 free posts for your business."

### 6.2 The micro-SaaS becomes our internal engine first
Plan 03 proposed a WhatsApp content assistant for customers (Phase 2). Under this model we build the same engine **for our own production first**:
- **Same core:** prompt library, Sudanese-dialect rules, brand-voice memory per client, WhatsApp delivery, queue and retry after outages.
- **Used by our reviewers first,** so quality problems surface inside the company, not with paying customers.
- **Data from real jobs** (edits reviewers make, rejected posts) becomes the dialect evaluation set.
- **Later (month 6+), only if demand shows:** open a self-serve tier for agencies and confident marketers. This is the plan 03 SaaS, but built on a tested engine. The gate from plan 03 still applies (30+ paid customers and 10+ asking for self-serve use).

---

## 7. Metrics

| Area | Metric | Target at launch (ASSUMPTION, to replace with real data after 30 jobs) |
|---|---|---|
| Demand | Sample requests per week | Track only for the first month |
| Conversion | Sample-to-paid rate | ≥ 25% |
| Activation (CPO KPI) | Share of paid clients who approve their first output | ≥ 80% |
| Quality | First-pass QA PASS rate | ≥ 80% |
| Quality | Revision rounds per output | ≤ 1 on average |
| Speed | On-time delivery (excluding logged outages) | ≥ 95% |
| Retention (CPO KPI) | Retainer clients still paying in month 3 | ≥ 60% |
| Refunds (CPO KPI) | Refunds as share of revenue | ≤ 5% |
| Adoption (CPO KPI) | Clients using 2+ offers | ≥ 20% by month 4 |
| Economics | Reviewer hours per unit, per offer | Falls month over month |
| Economics | Contribution margin per offer | Meets the Section 2 table |
| Payments | Deposits confirmed vs claimed; fake-screenshot attempts | Log every case |
| Operations | Hours of SLA pause from outages | Log; report monthly |
| Mix | Revenue by segment and by payer type (SDG vs USD) | Track from day one (R02 advice) |

---

## 8. Next steps and owners

| # | Action | Owner | Gate |
|---|---|---|---|
| 1 | Approve this portfolio and the 5 launch offers | CEO, then Board | Board |
| 2 | Approve the price list, the deposit/refund policy and the Bankak receiving account | Board | **Board-gated** |
| 3 | Write PRD-style one-pagers for O1, O3, O4, O5, O10 (acceptance criteria per output unit) | Product Manager | CPO approves |
| 4 | Design the 5 intake forms, sample watermarks and delivery message templates | UX/UI Designer | QA gate |
| 5 | Recruit and test Reviewer 1 (paid test task: edit 10 posts) | CEO / Founder | Board decision 6 in plan 03 |
| 6 | Ramadan offer (O10): announce by early January 2027 | Marketing, CPO | Board approves outreach |
| 7 | Legal check for O7 (supply chain, sanctions) and the data rule in 5.5 | Legal | Before O7/O2 launch |
| 8 | Add 5 interview questions on outputs and willingness to pay per output to the customer-discovery guide | Market Analyst | none |

---

## 9. What is not verified

1. Every price, cost and margin in this file (ASSUMPTION). Reviewer rate, tool costs and fee rates are not benchmarked.
2. Willingness to pay per output in Sudan. Nothing tested.
3. Sudanese-dialect quality of AI drafts and of text-to-speech.
4. Whether Meta/TikTok ads can be paid from Sudan (affects O9).
5. Exchange rate R = 11,000 SDG/USD.
6. Agricultural season timing and voice-note preference (general knowledge, not sourced).
7. Ramadan 2027 start date (astronomical estimate; depends on moon sighting).
8. Legal position of O7 exports and gum arabic supply chains.

---

## New sources (this file)

- [N1] BCG, Rethinking B2B software pricing in the era of AI (2025) - https://bcg.com/publications/2025/rethinking-b2b-software-pricing-in-the-era-of-ai
- [N2] RSM, SaaS vendors must adjust pricing models as agentic AI transforms the industry - https://rsmus.com/insights/industries/technology-companies/saas-vendors-pricing-models-ai.html
- [N3] TechTarget, Outcomes-based AI pricing works in theory, but in practice? - https://www.techtarget.com/it-strategy/news/366651390/Outcomes-based-AI-pricing-works-in-theory-but-in-practice
- [N4] Futurum Group, outcome-based pricing for AI agents - https://futurumgroup.com/press-release/will-outcomes-based-pricing-pricing-model-for-ai-agents-in-2025/
- [N5] a16z, AI is driving a shift towards outcome-based pricing (Dec 2024) - https://a16z.com/newsletter/december-2024-enterprise-newsletter-ai-is-driving-a-shift-towards-outcome-based-pricing/
- [N6] TechTarget, Outcome-based AI pricing hits a measurement problem - https://www.techtarget.com/news/Outcome-based-AI-pricing-hits-a-measurement-problem
- [N7] Prothom Alo / AFP, Sudan war hits crucial gum arabic business - https://en.prothomalo.com/international/africa/nse3xn1eb3
- [N8] Radio Dabanga, Sudan war paralyses gum arabic market in El Obeid - https://www.dabangasudan.org/en?p=20128776
- [N9] Al Jazeera, How is gum arabic fuelling the war in Sudan? (Jan 2026) - https://www.aljazeera.com/news/2026/1/6/how-is-gum-arabic-fuelling-the-war-in-sudan

Caveat: N1-N9 were read at search-result level in this session, not fetched page by page. Re-verify before external use.

---

## QA VERDICT (internal planning document): PASS
| Check | Result |
|---|---|
| Every number sourced or labelled ASSUMPTION | Yes |
| No invented customers, testimonials or statistics | Yes |
| Margin arithmetic recomputed | Yes (formula in Section 0, examples in Section 2) |
| Board gates flagged (prices, payment route, outreach, ads, legal) | Yes |
| Customer-facing use | **Not cleared.** Prices are PROPOSED; the Arabic offer copy is not yet written or reviewed |
