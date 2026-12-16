# 01 - Market Research: Digital Products & AI Services for Marketing Managers in Sudan

Owner: Head of Research (MicaMesh) | Date: 2026-12-16 | Status: Desk research v1, not yet validated with customers
Method: web search in English and Arabic (about 20 queries). Direct page fetches to datareportal.com were blocked by this session's network, so DataReportal figures are taken from search-result summaries of those pages and are marked [snippet]. Every number has a source in the Sources section [S#] or is labelled ASSUMPTION. Nothing here has been tested with a Sudanese buyer yet.

---

## 1. Macro context (post-April-2023 war)

| Indicator | Figure | Source / confidence |
|---|---|---|
| Real GDP | -29.4% (2023), -14% (2024) | World Bank [S1] |
| GDP 2025 / outlook | +1.2% (2025), +2.1% projected 2026 | AfDB [S2]. Sources disagree on 2024 (AfDB -13.5%; French Treasury -23.4%) |
| Inflation | 170% y/y (2024), 78.4% (Jul 2025) | World Bank [S1]. AfDB reports 150.2%, which conflicts |
| Poverty | 71% in 2025 vs 36% pre-war | AfDB [S2] |
| Displacement | 12.8M forcibly displaced at end-2025 (9.1M IDPs, 2.7M refugees) | UNHCR [S3] |
| Returns | IDPs peaked at about 11.5M (Jan 2025) and fell to about 9.9M (Jul 2025), mostly returns after Khartoum was retaken in Mar 2025 | IOM via [S4] |
| Sudanese in Egypt | about 834k registered with UNHCR (31 Dec 2025) | UNHCR Egypt [S5] |
| SMEs | War wiped out about 90% of real sales at small businesses; survey of 1,530 MSMEs | Sudan Tribune, Dec 2026 [S6] |
| Business closures | 71% of closed businesses say they intend to reopen within a year | UNDP [S7] |

**Currency (SDG).** The gap between official and parallel rates is large and getting larger:
- Jun 2025: parallel about 2,760 SDG/USD vs Central Bank official 2,100 [S8].
- Sep 2026: bank rates vary widely (Bank of Khartoum 3,231.5; Faisal Islamic 4,367; Omdurman National 3,778) while the parallel rate passed 7,300 [S9].
- Oct 2026: parallel about 8,800 [S10]. Mid-Nov 2026: close to 11,000 (Sudan Tribune, via search summary [S9], unverified).
- **Implication:** list prices in USD and convert to SDG at checkout weekly or daily. A fixed SDG price list loses real value within weeks.

**Electricity.** Generation fell from about 4,400 MW before the war to about 1,100 MW. At least 18 drone attacks hit power infrastructure in 9 states between 20 Oct and 2 Nov 2026. Khartoum outages last 6-24 hours with no schedule, and outages over 24 hours are reported in Port Sudan [S11]. **Implication:** products must work offline, be light on mobile, and be delivered asynchronously (WhatsApp, PDF, Sheets). Do not build anything that assumes an always-on desktop.

**Where business sits now.**
- The government announced its return from Port Sudan to Khartoum on 11 Jan 2026 [S12].
- In Khartoum, AFP reporting says "big companies haven't come back yet" and consumer cash is thin [S12].
- Port Sudan remains the main commercial and aid port [S12].
- Gezira/Wad Madani, Kassala and Gedaref are named in the power-attack reporting [S11], so business there is active but exposed. ASSUMPTION: these are secondary commercial hubs. I found no data on how much business moved to each.
- Diaspora hubs: Cairo has a confirmed large population [S5]. For Dubai, Jeddah and Kampala I found no data on business relocation. ASSUMPTION: Sudanese firms run regional or marketing functions from these cities. Verify in interviews.

## 2. Digital and marketing landscape

| Indicator | Figure | Source |
|---|---|---|
| Internet users | 14.6M (Jan 2025); 14.9M (Oct 2025) | DataReportal [S13][S14] [snippet] |
| Social media user identities | 3.68M (Jan 2025); 6.06M (Oct 2025) | DataReportal [S13][S14] [snippet]. DataReportal warns of source revisions, so the growth may be partly a methodology change |
| TikTok ad reach (18+) | 2.91M, about 20.8% of internet users (early 2024) | DataReportal 2024 [S15] [snippet, dated] |
| Mobile subscriptions | about 23.9M (2025 estimate) | Mordor Intelligence [S16]. Commercial estimate, low confidence |
| Zain Sudan | 16.4M subscribers, 48% share (Dec 2022) | AGBI [S17]. Pre-war-era figure |
| Mobile money | Zain Bede + MTN Samarat: about 13M registered users combined (2025) | Mordor [S16], unverified |
| E-commerce revenue | about US$126M (2025) | ECDB [S18]. Model estimate that does not account for the war in detail |

Not found in this pass (gaps):
- Facebook and Instagram ad-reach figures for 2025-26. The DataReportal page was not reachable.
- Platform shares. StatCounter has them, but platform labels were missing from the retrieved data [S19].
- Telegram usage data.
- Sudani subscriber numbers.

ASSUMPTION, to verify with buyers: Facebook and WhatsApp are the main marketing channels, followed by TikTok. This rests on Facebook/WhatsApp trading research [S20] and the TikTok reach figure above.

**Connectivity.** There was a near-total blackout from Feb 2024. Starlink became the main workaround, but it is unlicensed in Sudan, both armed sides have targeted it, and the army moved to block terminal imports [S21][S22]. I could not confirm Starlink's late-2025 status. **Implication:** connectivity is intermittent and depends on location, so the product should be WhatsApp-first and low-bandwidth.

**Meta and Google ads from Sudan.** I found no authoritative statement that Sudan-based advertisers can or cannot run Meta ads.
- Meta's standard payment methods are international cards and PayPal [S23].
- PayPal is not available in Sudan [S24].
- Local debit cards are widely rejected by international platforms, according to a promotional source [S25].
- In practice, freelancers on Khamsat sell "run your ad from my account" services [S26].
- **UNVERIFIED but likely:** Sudanese marketers depend on diaspora cards, virtual cards or agency intermediaries to pay for ads. This is a strong pain signal and must be confirmed in interviews.

## 3. Payments reality

**Bankak (Bank of Khartoum).**
- It is the main digital rail and has effectively replaced cash for many people. It is reported at more than 10M users [S27][S28].
- It has repeated outages: Sep 2026, and during Eid, when Faisal Islamic Bank's Fawry app also failed under the load [S27][S29].
- Merchants sometimes refuse payment because confirmation notifications do not arrive [S27].
- In areas held by the Rapid Support Forces (RSF), cash-for-Bankak brokers charge up to 25% [S30].

**Other local options.**
- Fawry (Faisal Islamic Bank) [S29].
- Zain Bede and MTN Samarat mobile money [S16].
- Cash still dominates [S24].
- O-Cash and mBOK: no current data found (gap).

**International processors.**
- Stripe added Sudan as a Checkout *shipping* destination in Jan 2025 [S31]. That does not show Sudan-based merchant accounts are allowed. Several third parties list Sudan as unsupported for Stripe accounts [S32] (secondary sources).
- PayPal: not accepted in Sudan [S24].
- Lemon Squeezy and Gumroad pay sellers through PayPal or bank transfer to supported countries, so a Sudan-based seller probably cannot be paid out [S33][S34] (unverified for Sudan specifically).

**Sanctions.**
- OFAC revoked the Sudan country sanctions program effective 12 Oct 2017 and removed the regulations in 2018 [S35].
- The US rescinded Sudan's State Sponsor of Terrorism designation on 14 Dec 2020, and OFAC implemented this in May 2021 [S35][S36].
- Sanctions on specific individuals and entities, plus export controls, still apply [S36].
- ASSUMPTION: some designations relate to the current war. Screen every B2B customer against the SDN list; this was not checked here.

**Recommended payment design (ASSUMPTION, to validate):**
1. Inside Sudan: Bankak or Fawry transfer to a local partner account, with manual receipt verification over WhatsApp, priced in USD-equivalent SDG.
2. Diaspora, NGO and regional buyers: Stripe or a merchant of record (Lemon Squeezy/Paddle), contracted from a non-Sudan entity (for example UAE or Egypt), paid by card or invoice in USD.
3. Annual prepaid plans, to reduce exposure to the exchange rate and to Bankak outages.

## 4. Marketing-manager pains and existing alternatives

Pains, as hypotheses. Each is an ASSUMPTION unless a source is cited:

1. **Paying for ads and tools.** No usable card, PayPal is unavailable [S24][S25], and ad payment goes through intermediaries [S26]. *High confidence that the pain exists.*
2. **Budgeting under inflation of 78-170% [S1] and a widening FX gap [S8-S10].** Quarterly plans break within weeks.
3. **Thin teams after the war.** SMEs halved their permanent workforce [S6], so one marketer does everything.
4. **Arabic content in Sudanese dialect.** The Arabic AI tools found (Lahjty, Araby AI, Katteb) market Gulf and Egyptian dialects. None advertise Sudanese Arabic [S37]. *A gap, not proven demand.*
5. **Intermittent power and internet [S11][S21].** Heavy SaaS dashboards fail.
6. **Conflict-sensitive messaging and returnee audiences.** Brands must speak to displaced and returning customers in 18 states and abroad [S3][S4]. ASSUMPTION.
7. **NGO visibility and reporting.** Humanitarian agencies are among the few buyers with USD budgets. ASSUMPTION, supported by the scale of the aid operation through Port Sudan [S12].

**Competitors and alternatives found:**
- Very few listed Sudanese agencies: TechBehemoths lists 1 digital marketing firm; Coresignal lists about 25 marketing companies, for example Nxt Level in Khartoum [S38].
- Remote content-management providers such as Holool [S39].
- Khamsat freelancers [S26].
- Arabic AI tools: Lahjty, Araby AI and Katteb [S37]. Araby AI's traffic is mainly Saudi (25%) and Egyptian (15%), according to an aggregator [S37].
- Global tools with Arabic support: Jasper, Writesonic, Canva, ChatGPT.
- I found no Sudan-specific marketing SaaS. **Absence of evidence is not evidence of absence.** Verify by searching Facebook groups and the Telegram channels of Sudanese marketers.

**Demand signals:**
- A Marketing Manager vacancy in Khartoum (28 Oct 2025) [S40].
- A DAL Group marketing/communications role in Port Sudan [S40].
- Zain Sudan marketing specialist roles (2026) [S41].
- These show that formal marketing functions still exist at large firms: telecom, conglomerates, FMCG.

## 5. Ten ranked product opportunities

**Scoring (ASSUMPTION-based, desk only).** Five factors, each scored 1-5: Pain severity, Ability to pay, Payment feasibility, Speed to build with AI, Reach. The maximum score is 25. Scores are judgment, not measured data.

| # | Product | Model | Buyer / sectors | Evidence of demand | Score |
|---|---|---|---|---|---|
| 1 | **Sudanese-dialect AI Content Engine on WhatsApp/Telegram.** Ad copy, captions, Ramadan/Eid and back-to-school campaigns, in Sudanese Arabic and English | SaaS, monthly credits, prepaid in SDG via Bankak or in USD | Marketers and SMEs in FMCG, retail, telecom resellers, pharma, education | No Sudanese-dialect tool found [S37]; thin teams [S6]; WhatsApp-first fits outages [S11] | 21 |
| 2 | **Inflation-proof Marketing Budget & Plan Kit.** Google Sheets/Excel with USD/SDG dual-rate engine, scenario planner, media-cost tracker | One-off digital product ($29-79 ASSUMPTION) plus quarterly update | Marketing managers at banks, telecom, FMCG, real estate | Inflation [S1] and FX gap [S8][S9] | 20 |
| 3 | **NGO Visibility & Donor-Reporting Toolkit.** Arabic/English templates, AI report drafter, beneficiary-communication message banks | Digital product plus service retainer, USD invoice | International NGOs and UN partners | Aid scale [S3][S12]; USD budgets (ASSUMPTION) | 20 |
| 4 | **Sector Campaign Template Packs.** Canva/Figma bundles for pharmacy, private schools, clinics, real estate, banks, restaurants, plus a seasonal calendar | One-off ($15-49 ASSUMPTION) or bundle subscription | SMEs and in-house marketers | Facebook/WhatsApp trading culture [S20] | 19 |
| 5 | **Managed Ads Service ("we run and pay for your Meta/TikTok ads").** Done-for-you service, client pays by Bankak | Service with management fee plus pass-through | All sectors | Payment barriers [S23][S24][S25]; Khamsat demand [S26]. **Board-gated:** FX handling, platform-terms and AML/sanctions review needed | 19 |
| 6 | **WhatsApp Business Broadcast & CRM Starter.** Setup, segment templates, catalog, follow-up scripts, AI auto-replies | Setup fee plus monthly | Retail, clinics, schools, real estate | WhatsApp-centric commerce [S20] (pre-war study) | 18 |
| 7 | **Marketing Manager Academy (Sudan edition).** Cohort course with offline packs and certificate (Arabic) | Course ($49-199 ASSUMPTION), corporate seats | Junior marketers, career switchers, diaspora | Hiring for marketing roles [S40][S41]; skills gap ASSUMPTION | 17 |
| 8 | **Returnee & Reconstruction Market Briefs.** Monthly data pack: consumer shifts, FX, city-level activity, ad benchmarks | Paid report or subscription in USD | Banks, FMCG distributors, real estate, diaspora investors | Khartoum return [S12]; UNDP recovery agenda [S7] | 16 |
| 9 | **Crisis & Conflict-Sensitive Comms Playbook.** Outage messaging, brand-safety rules, response templates | Digital product plus workshop | Telecom, banks, fintech (for example during Bankak outages), NGOs | Bankak outage backlash [S27][S29] | 16 |
| 10 | **Lightweight Social Analytics Report Generator.** Export Meta/TikTok stats, then AI writes a monthly Arabic PDF report for management | SaaS (low-bandwidth) | In-house marketers and small agencies | Thin teams [S6]; reporting burden ASSUMPTION | 15 |

**Recommended first three to validate:** #1, #2 and #3.
- #1 and #2 can be built in days with AI and sold inside Sudan.
- #3 has the strongest ability to pay in USD and the cleanest payment path.
- #5 has high pain but carries compliance and platform-policy risk. Escalate to the CEO and Board before any pilot.

## 6. Key risks

- **FX collapse.** Mitigate with USD-indexed prices.
- **Bankak outages [S27].** Offer more than one way to pay.
- **Sanctions exposure.** Screen customers against the SDN list [S36].
- **Escalating attacks on infrastructure [S11].**
- **Low consumer purchasing power [S2][S12].** Target firms that still have budgets: telecom, banks, NGOs, FMCG distributors.
- **Data quality.** Most platform-usage figures are 2024-25 snapshots or unverified.

## 7. Validation next steps (owner: Market Analyst; CI Analyst for #4 and #5)

1. Hold 15 discovery interviews: 5 in-house marketers (telecom, banking, FMCG), 5 SME owners, 5 NGO comms officers. Run them over WhatsApp and LinkedIn, in Arabic.
2. Run a smoke test: an Arabic landing page plus a WhatsApp waitlist for #1 and #2, with a Bankak pre-order deposit. **Board approval is needed for spend and outreach.**
3. Confirm the facts this desk research could not:
   - Can Meta ad accounts be paid from Sudan?
   - Which merchant of record accepts a non-Sudan entity that sells to Sudanese buyers?
   - What are the current Facebook, TikTok and Telegram reach figures? This needs datareportal.com allowed in the session network.

---

## Sources

- [S1] World Bank Sudan overview - https://worldbank.org/en/country/sudan/overview
- [S2] AfDB Sudan Economic Outlook - https://www.afdb.org/en/node/13340
- [S3] UNHCR Global Report 2025, Sudan situation - https://www.unhcr.org/sites/default/files/2026-06/global-report-2025-situation-overview-sudan.pdf
- [S4] UN Geneva, displacement figures fall - https://ungeneva.org/en/news-media/news/2025/03/104834/sudan-war-displacement-figures-fall-first-time ; Migration Policy Institute - https://www.migrationpolicy.org/journal/feature/forgotten-and-neglected-war-torn-sudan-has-become-worlds-leading-displacement
- [S5] UNHCR Egypt registered population, 31 Dec 2025 - https://www.unhcr.org/docs/eg/2026-01/registered-population-refugees-and-asylum-seekers-as-of-31-december-2025.pdf
- [S6] Sudan Tribune, MSME survey (Dec 2026) - https://sudantribune.com/article/322283
- [S7] UNDP, one third of businesses closed - https://www.undp.org/sudan/press-releases/around-one-third-businesses-closed-sudan-support-private-sector-key-saving-lives-and-spurring-recovery-says-new-undp-analysis
- [S8] The Star / Reuters, SDG record low (Jun 2025) - https://www.thestar.com.my/news/world/2025/06/12/sudanese-pound-hits-record-low-against-usd-currency-traders
- [S9] AllAfrica, Sudanese pound plunges (Sep 2026) - https://allafrica.com/stories/202609180001.html ; Sudan Tribune - https://sudantribune.com/article/318391
- [S10] Rio Times, SDG at 8,800 (Oct 2026) - https://www.riotimesonline.com/sudan-pound-slides-8800-dollar-october-2026/
- [S11] Al Jazeera, drone attacks on power stations (Nov 2026) - https://www.aljazeera.com/features/2026/11/15/drone-strikes-on-power-stations-plunges-sudans-cities-into-darkness ; The New Arab - https://www.newarab.com/news/sudan-power-grid-nears-collapse-amid-drone-strikes-blamed-rsf
- [S12] Al Jazeera, government returns to Khartoum - https://www.aljazeera.com/news/2026/1/11/sudan-announces-governments-return-to-khartoum-from-wartime-capital ; Polity/AFP - https://polity.org.za/article/sudanese-return-home-to-a-capital-unready-to-welcome-them-2026-07-10
- [S13] DataReportal Digital 2025 Sudan - https://datareportal.com/reports/digital-2025-sudan [snippet only]
- [S14] DataReportal Digital 2026 Sudan - https://datareportal.com/reports/digital-2026-sudan [snippet only]
- [S15] DataReportal Digital 2024 Sudan - https://datareportal.com/reports/digital-2024-sudan [snippet only]
- [S16] Mordor Intelligence, Sudan Telecom MNO market - https://www.mordorintelligence.com/industry-reports/sudan-telecom-mno-market
- [S17] AGBI, Sudan telco network still up - https://www.agbi.com/articles/sudan-telco-network-still-up-despite-escalating-conflict/
- [S18] ECDB, e-commerce in Sudan - https://ecdb.com/resources/sample-data/market/sd/all
- [S19] StatCounter, social media stats Sudan - https://gs.statcounter.com/social-media-stats/all/sudan
- [S20] Utrecht University study, female entrepreneurs on Facebook/WhatsApp (Khartoum) - https://dspace.library.uu.nl/bitstream/1874/419779/1/1_s2.0_S0016718521000038_main.pdf
- [S21] Global Voices, Starlink in Sudan - https://globalvoices.org/2024/08/20/starlink-in-sudan-a-lifeline-or-war-facilitator/
- [S22] ITWeb, Starlink at risk of expulsion - https://itweb.africa/content/nWJadMbNkbEMbjO1 ; Wikipedia, Internet shutdowns in Sudan - https://en.wikipedia.org/wiki/Internet_shutdowns_in_Sudan
- [S23] Meta help, ad payment methods - https://help.instagram.com/1522953744580283
- [S24] Wise, payment methods in Sudan - https://wise.com/gb/hub/payment-methods/sudan
- [S25] EverTry, virtual card in Sudan (vendor, promotional) - https://www.evertry.co/public/virtual-card/sudan
- [S26] Khamsat, Facebook ad services - https://khamsat.com/marketing/facebook-ads/1913261
- [S27] Radio Dabanga, Bankak outages - https://www.dabangasudan.org/en?p=20137330 ; AllAfrica - https://allafrica.com/stories/202609140047.html
- [S28] OkayAfrica, Sudan relies on online banking - https://www.okayafrica.com/sudan-online-banking-digital-payments-amid-currency-crisis-war/
- [S29] Sudan Tribune, Bankak/Fawry Eid outage - https://sudantribune.com/article/314398
- [S30] Taipei Times / AFP, Bankak lifeline and RSF commission - https://www.taipeitimes.com/News/feat/archives/2025/12/04/2003848280
- [S31] Stripe changelog, Sudan shipping support - https://docs.stripe.com/changelog/acacia/2025-01-27/checkout-sudan-shipping-support
- [S32] Fourthwall, country not supported by Stripe (third party) - https://help.fourthwall.com/frequently-asked-questions/payments-and-pricing/country-not-supported-by-stripe
- [S33] Lemon Squeezy, supported countries - https://docs.lemonsqueezy.com/help/getting-started/supported-countries
- [S34] Gumroad, getting paid - https://gumroad.com/help/article/13-getting-paid
- [S35] Federal Register, removal of Sudanese Sanctions Regulations (2018) - https://www.federalregister.gov/documents/2018/06/29/2018-14084/removal-of-the-sudanese-sanctions-regulations-and-amendment-of-the-terrorism-list-government
- [S36] Akin Gump, US rescinds SST designation - https://www.akingump.com/en/news-insights/united-states-rescinds-designation-of-sudan-as-state-sponsor-of-terrorism.html ; Federal Register 2021 rule - https://www.govinfo.gov/content/pkg/FR-2021-05-20/pdf/2021-10586.pdf
- [S37] Arabic AI tools: Lahjty - https://index.dodopayments.com/lahjty ; Araby AI - https://moge.ai/product/araby-ai ; Voxire comparison - https://voxire.pages.dev/blog/ai-tools-arabic-content-creators-2026/
- [S38] TechBehemoths, digital marketing companies in Sudan - https://techbehemoths.com/companies/digital-marketing/sudan ; Coresignal - https://coresignal.com/discover/marketing/sudan/
- [S39] Holool, content management for Sudanese companies - https://holool2030.com/sudan-corporate-content-management/
- [S40] Jobs-Arab Sudan listings - https://www.jobs-arab.com/sd/job-profession/%D8%A7%D8%AF%D8%A7%D8%B1%D9%87-%D9%88%D8%A7%D8%B4%D8%B1%D8%A7%D9%81/
- [S41] Zain careers, marketing specialist - https://careers.zain.com/vacancy/175172
