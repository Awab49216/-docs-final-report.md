**Sudani Business Sales Enablement Portal**

Final Report

**Consolidated Architecture, Experience, Security, Delivery & Roadmap
Recommendations**

Prepared for the Sudani Business Sales Enablement Portal Program

August 2026

*Synthesizes Assessment Phases 1--8*

**1. Executive Summary**

Sudani Business asked for more than a microsite: a platform that serves
Sales, CX, and customers with guided discovery, recommendations,
objection handling, FAQs, sales kits, and AI-assisted proposal
generation on one system. Across eight assessment phases, this program
evaluated that ambition from every angle a CTO, enterprise architect,
and product strategist would each independently insist on ---
architecture, experience, content, security, delivery pipeline,
organization, hosting, and sequencing --- and this report consolidates
all of it into one final, decision-ready recommendation.

The core recommendation is unchanged from Phase 1 onward and has
survived every subsequent stress-test: a custom-built experience and
AI-orchestration layer (Next.js/React frontend, .NET modular-monolith
backend) on top of largely-bought commodity infrastructure (Microsoft
Entra ID for identity, a licensed headless CMS, Azure OpenAI for the LLM
itself), hosted Azure-primary with a narrow, purpose-built Sudani Cloud
(internal) segment for data that must stay in-country, delivered by a
right-sized 15-role team through a five-stage roadmap that earns AI and
ecosystem capability rather than assuming it from day one.

+-----------------------------------------------------------------------+
| **One open decision this report cannot make for you**                 |
|                                                                       |
| The brand guideline names the sub-brand \"Sudani Business,\" while    |
| the program itself has been referred to as \"Sudani Cloud\" since     |
| inception. This report continues the working assumption used since    |
| Phase 2b --- \"Sudani Business\" as the product name --- but this is  |
| a naming decision only Sudani\'s brand/marketing stakeholders can     |
| finalize, and it should be resolved before any of this material is    |
| circulated externally. See Section 20.                                |
+-----------------------------------------------------------------------+

Where this report adds analysis beyond Phases 1--8: it evaluates
build-vs-buy and named commercial platform alternatives head-on
(Sections 3--4), which no earlier phase did explicitly since Phase 1
moved directly to a recommended custom architecture; it assesses the
current state and the evidence gaps behind these recommendations
honestly (Section 2); and it consolidates cost, complexity, and risk
into single master views (Sections 17--18) rather than leaving them
scattered across eight separate documents.

**2. Current State Assessment**

+-----------------------------------------------------------------------+
| **A note on evidence**                                                |
|                                                                       |
| No formal current-state audit (stakeholder interviews, system         |
| inventory, analytics review) was commissioned for this program ---    |
| the observations below are inferred from the materials actually       |
| reviewed: the Sudani Business B2B Brand Identity & Launch Strategy    |
| deck (Phase 2b), the existing offline/reference portal mockup         |
| embedded in that same deck, and the absence of any prior digital      |
| sales-enablement platform in scope. Treat this section as a set of    |
| working assumptions to validate in a short discovery workshop at the  |
| start of Roadmap Stage 1 (Phase 8), not as a verified baseline.       |
+-----------------------------------------------------------------------+

**2.1 What Appears to Exist Today**

-   **Brand identity:** A recently finalized B2B brand system (Sudani
    Business --- colors, typography, iconography, tone) with a reference
    landing-page concept, but no evidence of that system being
    implemented in a live, functioning digital sales portal yet.

-   **Sales enablement content:** Product/service information, sales
    scripts, and FAQs likely exist today as scattered collateral ---
    decks, PDFs, informal documents --- rather than as structured,
    searchable, reusable content, based on the explicit ask for a
    content architecture (Phase 3) built from scratch.

-   **Identity infrastructure:** This program has assumed throughout
    (Phases 1, 4, 6, 7) that Sudani already operates Microsoft 365/Entra
    ID for internal identity --- a reasonable assumption for an
    enterprise of this scale, but one that should be confirmed, not
    assumed, before Roadmap Stage 1 begins.

-   **Core business systems:** CRM and billing/OSS-BSS systems are
    presumed to already exist and to sit outside this program\'s scope
    (Phase 7 §3.1 treats them as integration targets, not something to
    be built) --- their actual maturity, API availability, and
    documentation quality are unverified and flagged as a Stage 4
    dependency risk (Phase 8).

-   **AI/knowledge capability:** No evidence of an existing AI
    assistant, knowledge base, or search capability for Sales, CX, or
    customers --- this is being built from zero starting in Roadmap
    Stage 3, not migrated from an existing system.

**2.2 Gaps This Program Exists to Close**

-   No single system serving Sales, CX, and customers together ---
    today\'s model (inferred) is siloed collateral and manual,
    person-dependent knowledge transfer.

-   No structured content model or metadata taxonomy --- content, if it
    exists, is not tagged by segment, industry, journey stage, or
    business goal, making personalization and AI grounding impossible
    without the Phase 3 work.

-   No formal security/governance model for a customer-facing digital
    platform handling PII --- Phase 4 builds this from first principles
    rather than extending an existing one.

-   No prior digital delivery pipeline (CI/CD, environments, release
    process) purpose-built for this platform --- Phase 5 assumes
    greenfield tooling.

**2.3 Recommended First Action**

Before Roadmap Stage 1 (Phase 8) formally begins, run a
two-to-three-week current-state discovery workshop with Sudani IT, Sales
leadership, and CX leadership to confirm or correct the assumptions
above --- specifically the Entra ID baseline, CRM/billing API readiness,
and the true state of existing sales content --- since several
downstream recommendations (Sections 9, 10, 14, 19) are built directly
on top of them.

**3. Build vs. Buy Analysis**

The honest answer is not \"build everything\" or \"buy a platform\" ---
it\'s a layered decision. Commodity capability should be bought; the
capability that actually differentiates this portal from a generic
microsite should be built.

**3.1 What Should Be Bought**

-   **Identity:** Microsoft Entra ID / Entra External ID --- already the
    enterprise standard (Section 10); building custom identity would be
    pure risk with zero differentiation value.

-   **The LLM itself:** Azure OpenAI Service --- training or hosting a
    proprietary model is not a rational choice at this scale; the value
    is in what is built around a bought model (Section 11), not the
    model itself.

-   **The CMS engine:** A licensed headless CMS product (Phase 3) rather
    than a custom-built content database and editing UI --- content
    management is a solved, commodity problem.

-   **Infrastructure primitives:** Azure PaaS services (App Service,
    Azure SQL, Key Vault, Monitor) rather than self-managed servers ---
    undifferentiated heavy lifting best left bought.

**3.2 What Should Be Built**

-   **The experience and orchestration layer:** The frontend, the API
    layer, the guided-discovery logic, the recommendation engine, and
    the RAG orchestration that ties content, search, and the LLM
    together --- this is precisely the part no off-the-shelf product
    delivers, and it\'s the actual value proposition described in the
    original brief.

-   **Proposal generation and objection handling workflows:** These are
    specific to Sudani\'s product catalog, pricing model, and sales
    process --- a generic platform feature would be a worse fit than a
    purpose-built one, and this is where competitive differentiation
    actually lives.

-   **The content and metadata model:** Phase 3\'s twelve content types
    and six-dimension taxonomy are specific to how Sudani\'s
    Sales/CX/customer audiences actually think about products and
    journeys --- a vendor\'s generic content model would force Sudani\'s
    process to bend to the tool instead of the reverse.

**3.3 Why Not Buy a Complete Portal Product**

Section 4 evaluates specific commercial alternatives in detail, but the
structural reason to reject a full \"buy\" strategy is the same one that
shows up in every comparison: commercial portal products are built to be
broadly applicable, which means the guided discovery, AI-assisted
proposal generation, and objection-handling workflows this brief
explicitly asked for would still need to be custom-built on top of any
of them --- at which point the license cost of the underlying platform
becomes pure overhead with no offsetting benefit for the part of the
system that actually matters most.

**4. Platform Options Comparison Matrix**

Four realistic platform strategies were compared on the dimensions that
actually drive this decision. \"Custom Build\" is the architecture
recommended since Phase 1; the alternatives are evaluated on their own
merits, not as strawmen.

  --------------------------------------------------------------------------------------------------------------------
  **Dimension**    **Custom Build           **Microsoft Power    **Salesforce Experience    **Enterprise CMS as Portal
                   (Next.js/.NET/Azure)**   Pages**              Cloud**                    (e.g., Sitecore)**
  ---------------- ------------------------ -------------------- -------------------------- --------------------------
  Time to first    Moderate --- 3 months    Fast --- low-code,   Moderate --- fast for      Slow --- significant
  MVP              per Phase 8 Stage 1      days to weeks for a  CRM-embedded pages, slower configuration and
                                            basic shell          for custom flows           licensing lead time

  Customization    Unlimited --- full       Limited ---          Limited outside            Strong for
  depth            control of IA, workflow, constrained by Power Salesforce\'s own data     content/personalization,
                   and logic                Platform/Dataverse   model and UI patterns      weak for custom business
                                            patterns                                        workflow

  AI/RAG readiness Purpose-built for Azure  Copilot Studio       Einstein AI exists but is  AI/RAG would still be a
                   OpenAI + Azure AI Search available, but       Salesforce-data-centric,   custom bolt-on regardless
                   (Phase 1 §6)             shallower            not this portal\'s content of CMS choice
                                            RAG/orchestration    model                      
                                            control                                         

  Fit with         Native --- this is the   Native --- same      Poor --- introduces a      Neutral to poor depending
  existing         estate                   Microsoft ecosystem  second major vendor        on hosting model
  Azure/Entra ID                                                 identity/data ecosystem    
  estate                                                                                    

  License/vendor   No platform license; pay Per-user/per-app     Significant per-seat       High licensing plus
  cost profile     only for consumed Azure  licensing on top of  licensing, typically the   implementation-partner
                   services                 Azure consumption    highest of the four        cost

  Long-term        Highest --- no vendor    Bounded by Power     Bounded by Salesforce\'s   Bounded by CMS vendor\'s
  flexibility      roadmap dependency for   Platform\'s product  product roadmap            roadmap and upgrade
                   core features            roadmap                                         cadence
  --------------------------------------------------------------------------------------------------------------------

**4.1 Where a Commercial Platform Would Actually Win**

If timeline pressure were severe enough that a 3-month MVP (Phase 8
Stage 1) were not acceptable, Microsoft Power Pages is the one credible
fallback worth naming explicitly: it stays inside the same Entra
ID/Azure ecosystem (no new vendor relationship), and could stand up a
basic, low-customization Sales-facing shell faster than a custom build.
It is not recommended as the primary strategy, because it would need to
be replaced or heavily extended the moment guided discovery, AI-assisted
proposal generation, or the Phase 3 content model are required --- but
it is worth naming as the one legitimate \"buy\" alternative if the
timeline constraint changes.

**4.2 Recommendation**

**Custom Build, as designed across Phases 1--8, is confirmed as the
right strategy. It is the only option in the matrix that scores well on
AI/RAG readiness, Azure/Entra ID fit, and long-term flexibility
simultaneously --- the three dimensions that matter most given what this
portal is actually for.**

**5. Recommended Architecture**

Full detail in Phase 1. Summary: a modular-monolith backend (.NET 8)
rather than microservices --- enterprise-scale capability without the
operational overhead a small team (Phase 6) can\'t yet support ---
behind an Azure API Management gateway, with a Next.js/React/TypeScript
frontend, Azure SQL/PostgreSQL plus a headless CMS for structured
content, Azure AI Search for hybrid keyword/vector/semantic retrieval,
and Azure OpenAI Service as the core AI/RAG engine, all secured on
Microsoft Entra ID / Entra External ID.

  -----------------------------------------------------------------------
  **Layer**       **Recommendation**           **Rationale**
  --------------- ---------------------------- --------------------------
  Frontend        Next.js / React / TypeScript Modern DX, strong SSR/SEO
                                               story, large talent pool
                                               (Phase 6 hiring
                                               feasibility)

  Backend         .NET 8 modular monolith      Enterprise-grade without
                                               microservices\'
                                               operational overhead at
                                               this team size

  API layer       Azure API Management gateway Central RBAC enforcement
                                               point (Phase 4 §3), rate
                                               limiting, versioning

  Database        Azure SQL / PostgreSQL +     Transactional data,
                  headless CMS + Redis         structured content, and
                                               caching each handled by
                                               the right tool

  Search /        Azure AI Search (hybrid      Single index serves both
  retrieval       keyword + vector + semantic) traditional search and RAG
                                               retrieval (Section 12)

  AI              Azure OpenAI Service +       Enterprise data-handling
                  Copilot Studio for low-code  commitments, native Azure
                  channels                     integration (Section 11)

  Identity        Microsoft Entra ID + Entra   Single identity backbone
                  External ID                  for internal and
                                               customer/partner users
                                               (Section 10)
  -----------------------------------------------------------------------

**6. Technology Stack Recommendations**

The stack is deliberately narrow and entirely Microsoft/Azure-native ---
a direct consequence of the Section 4 platform decision and the Section
15 hosting recommendation, not a separate choice made in isolation.

-   Frontend: Next.js, React, TypeScript, Tailwind-based design system
    implementing the Phase 2b brand system.

-   Backend: .NET 8, C#, Entity Framework Core, REST APIs versioned
    through Azure API Management.

-   Data: Azure SQL (transactional), a licensed headless CMS (content),
    Redis (caching/session), Azure AI Search (retrieval index).

-   AI: Azure OpenAI Service (GPT-family models), Azure AI Search for
    RAG retrieval, Copilot Studio for lightweight conversational
    surfaces.

-   Identity & security: Entra ID, Entra External ID, Azure Key Vault,
    Microsoft Defender for Cloud, Microsoft Sentinel.

-   DevOps: GitHub (source control), Azure Pipelines (CI/CD execution),
    Bicep (infrastructure-as-code), Azure Container Registry.

-   Testing: xUnit/Jest, Playwright (E2E), axe-core (accessibility),
    k6/Azure Load Testing (performance).

**7. UI/UX Strategy**

Full detail in Phases 2 and 2b. Summary: a five-hub information
architecture (Discover, Sell, Support, Learn, Account) replacing a
traditional page-tree microsite, personalized by role and journey stage,
built on the Sudani Business brand system (Sudani Blue, Cool Black,
Sunset Orange; Aktiv Grotesk typography; the torn-circle motif) with
full bilingual Arabic/English and RTL/LTR support, and WCAG AA
accessibility as a hard requirement, not an aspiration.

-   **Navigation & IA:** Hub-and-spoke model (Phase 2 §2) replacing flat
    page trees --- scales to twelve content types (Phase 3) without
    navigation sprawl.

-   **Personalization:** Role- and journey-stage-aware homepage and
    dashboards (Phase 2 §11), bounded by the consent model in Section 9
    --- conservative by design, not maximal.

-   **Mobile & offline:** PWA with offline caching (Phase 2 §6) ---
    directly supports the Section 18 business-continuity fallback for
    Sales/CX during outages.

-   **Brand alignment:** Full application of the Sudani Business B2B
    identity system (Phase 2b), validated against the brand guideline
    deck rather than designed independently of it.

**8. Database Strategy**

Full detail in Phase 3. Summary: twelve content types (Products,
Services, Whitepapers, Guides, Tutorials, Success Stories, Customer
Journeys, Learning Paths, FAQs, Assessments, Videos, News & Updates)
share one composable base schema in a headless CMS, tagged against a
six-dimension metadata taxonomy (Segment, Industry, Customer Type,
Product Category, Journey Stage, Business Goal), with content modeled
once and reused across Sales/CX/customer surfaces through metadata
filtering rather than audience-specific copies.

-   **Structured over free text:** Every field that can be a controlled
    value is one --- this is what makes faceted search, RBAC filtering,
    and AI grounding reliable rather than best-effort.

-   **Bilingual by design:** Every user-facing text field is modeled as
    an Arabic/English pair, not as parallel content types per language
    --- avoids content-sync drift between languages.

-   **Governance:** A Draft → Review → Approved → Published workflow
    (Phase 3 §3.7) gates what reaches both the CMS and, critically, the
    Azure AI Search RAG index (Section 11) --- nothing enters what the
    AI can say without human approval.

**9. Security Architecture**

Full detail in Phase 4. Summary: security controls are organized around
a dual checklist --- the OWASP Top 10 for web applications, and the
OWASP Top 10 for LLM Applications, treated as complementary rather than
one covering the other --- layered on top of a four-tier data
classification model (Public, Internal, Restricted, Customer PII), each
with a distinct encryption and handling requirement.

  -----------------------------------------------------------------------
  **Control Area**    **Approach**
  ------------------- ---------------------------------------------------
  Application         OWASP Top 10 (Web) + OWASP Top 10 (LLM) as a joint
  security            checklist; secure SDLC with SAST/DAST and annual
                      pentesting

  Data protection     Classification-driven encryption (platform +
                      field-level for sensitive data), Key Vault-managed
                      secrets, DLP on export and AI output

  Data privacy        Privacy-by-design minimization, explicit consent
                      for personalization, data residency validated
                      against NTC/telecom regulation (Section 15)

  Logging &           Azure Monitor/Sentinel centralized logging, shared
  monitoring          security + product telemetry pipeline, defined
                      alerting and review cadence

  Compliance          GDPR-equivalent baseline, ISO 27001-aligned
                      controls, living compliance register,
                      NTC/telecom-specific validation still pending legal
                      confirmation
  -----------------------------------------------------------------------

**10. Identity & Access Model**

Full detail in Phase 4 §2--3. Summary: a single identity backbone ---
Microsoft Entra ID for internal users (Sales, CX, Content Owners,
Admins) and Microsoft Entra External ID for the customer-facing tier ---
with no parallel or shadow identity store, and RBAC enforced at three
defense-in-depth layers so that even an application-layer bug cannot
leak restricted content.

-   **Role model:** Sales Rep, Sales Manager, CX Agent, CX Supervisor,
    Content Owner/Admin, Portal Admin, and Customer
    (unauthenticated/authenticated/partner) --- each mapped 1:1 to an
    Entra ID security group or app role.

-   **Enforcement layers:** (1) API Management gateway ---
    coarse-grained; (2) application/service layer --- fine-grained; (3)
    data layer --- Azure AI Search and database queries apply
    audience-visibility filters directly, so RBAC cannot be bypassed by
    querying the index or database directly.

-   **Governance:** Quarterly Access Reviews, Privileged Identity
    Management (PIM) for just-in-time elevation, and segregation of
    duties between content authoring and content approval.

**11. AI Strategy**

Full detail in Phase 1 §5--6 and Phase 4 §1.2. Summary: a five-layer RAG
architecture (Ingestion → Retrieval → Orchestration → Delivery →
Feedback) built on Azure OpenAI Service and Azure AI Search, powering
four assistants --- Knowledge Bot, Sales Assistant, CX Assistant, and
Product Advisor --- plus a metadata-driven recommendation engine, with
RBAC filters enforced at retrieval time so no assistant can ever surface
content its user isn\'t entitled to see.

-   **Guardrails:** The full OWASP Top 10 for LLM Applications control
    set (Phase 4 §1.2) --- prompt-injection defenses, output handling,
    mandatory source citation, and human-in-the-loop approval before any
    agentic action (Section 19, Roadmap Stage 5).

-   **Content gating:** Nothing enters the RAG index without passing the
    Phase 3 §3.7 publishing workflow --- the AI is only ever as
    trustworthy as the governed content it\'s grounded in.

-   **Sequencing:** AI is deliberately not part of the MVP (Phase 8
    Stage 1) --- it launches in Stage 3, once a real content corpus
    exists to ground it in, rather than shipping day one with nothing
    meaningful to retrieve.

**12. Search Strategy**

Full detail in Phase 1. Summary: Azure AI Search was selected over
Elasticsearch and Algolia specifically because it is the only option
that natively unifies traditional keyword search and AI/RAG vector
retrieval in a single managed index, avoiding a second search
infrastructure running in parallel with the AI pipeline.

  -----------------------------------------------------------------------
  **Option**                **Verdict**
  ------------------------- ---------------------------------------------
  Azure AI Search           Native Azure integration, hybrid
  (recommended)             keyword+vector+semantic search, doubles as
                            the RAG retrieval layer --- one system, not
                            two

  Elasticsearch             Mature and flexible, but adds a second
  (self-managed or Elastic  infrastructure to operate and secure
  Cloud)                    alongside Azure AI Search-equivalent RAG
                            tooling

  Algolia                   Excellent typeahead/UX-focused search, but a
                            poor fit for RAG retrieval and enterprise
                            RBAC-filtered search
  -----------------------------------------------------------------------

**13. Governance Framework**

Full detail in Phase 4 §11 and Phase 3 §3.7. Summary: governance
operates on two coordinated but distinct tracks --- technical change
control (environment-gated deployments, Standard/Normal/Emergency change
categories) and content/configuration change control (the publishing
workflow, plus a distinct review category for AI prompt/RAG
configuration changes) --- both overseen by a lightweight, weekly Change
Advisory Board rather than a heavyweight enterprise process.

-   **Technical governance:** Standard changes (routine content) flow
    without additional approval; Normal changes (features,
    infrastructure) require CAB review; Emergency changes follow an
    expedited path with mandatory post-incident review.

-   **Content governance:** Draft → Review → Approved → Published, with
    taxonomy/metadata changes requiring the content-operations owner\'s
    explicit approval to prevent uncontrolled taxonomy sprawl.

-   **AI governance:** System prompt and RAG configuration changes are a
    distinct, reviewed change category --- not bundled into routine code
    or content changes, given their direct impact on what the AI can say
    and access.

**14. DevOps Strategy**

Full detail in Phase 5. Summary: GitHub for source control and code
review, Azure Pipelines for CI/CD execution, trunk-based development
with protected branches, a build-once/promote-everywhere release model
through four environments (Dev/Test/UAT/Prod), blue-green Production
deployment, and Semantic Versioning with every Production release
traceable to one immutable, tagged baseline.

  -----------------------------------------------------------------------
  **Practice**   **Approach**
  -------------- --------------------------------------------------------
  Branching      Trunk-based, short-lived feature branches, protected
                 main, required PR review and status checks

  Testing        Unit → integration → E2E → accessibility → performance →
                 AI evaluation suite, gated progressively through
                 environments

  Release        Build once, promote the same artifact through every
                 environment; feature flags decouple deploy from release

  Rollback       Blue-green traffic rollback, automated health-triggered
                 rollback, independently revertible content/AI
                 configuration

  Versioning     Semantic Versioning (MAJOR.MINOR.PATCH); every
                 Production deployment is a tagged, immutable baseline
  -----------------------------------------------------------------------

**15. Hosting Recommendation**

Full detail in Phase 7. Summary: a Hybrid strategy --- Azure-primary for
the application, AI/RAG, and all elastic customer-facing components,
with a deliberately narrow Sudani Cloud (internal) segment reserved for
data that genuinely requires in-country residency or that already lives
on Sudani\'s own internal systems of record (billing, CRM).

-   **Why not pure Azure:** Leaves the Phase 4 §5 data-residency
    question structurally unresolved rather than addressed.

-   **Why not pure Sudani Cloud:** Cannot credibly deliver Azure
    OpenAI/Azure AI Search-equivalent AI capability without a costly,
    redundant separate build.

-   **Why not AWS:** No material capability advantage over Azure for
    this program, and it would discard five phases of completed
    Azure-native design work for no compelling reason.

-   **Connectivity:** Redundant ExpressRoute or site-to-site VPN, with
    Entra ID extended as the single identity plane across both segments
    --- no separate Sudani Cloud identity store.

**16. Team Structure & Skills Matrix**

Full detail in Phase 6. Summary: fifteen roles across four layers ---
governance (Product Owner, Program Manager, Solution Architect,
Enterprise Architect), delivery squad (UI/UX Designer, Frontend/Backend
Developers, Database Engineer, DevOps Engineer, Security Engineer, QA
Engineer, AI Engineer), content/knowledge operations (Content Manager,
Knowledge Manager), and run (Support Team) --- sized to ramp and taper
deliberately rather than being staffed at full intensity for the
program\'s entire life.

  ------------------------------------------------------------------------
  **Role**                     **Level**        **Engagement**
  ---------------------------- ---------------- --------------------------
  Product Owner                Senior           Full-time, continuous

  Program Manager              Senior           Full-time through Launch,
                                                part-time in Run

  Solution Architect           Senior/Lead      Full-time in Design/Build

  Enterprise Architect         Principal/Lead   Part-time/advisory
                                                throughout

  UI/UX Designer               Mid-Senior       Full-time in Design/Build

  Frontend / Backend           Mid-Senior       Full-time in Build/Launch
  Developers (x2 each)                          

  Database Engineer            Senior           Full-time in Build, shared
                                                post-launch

  DevOps Engineer              Senior           Full-time, continuous

  Security Engineer            Senior           Full-time in Build/Launch,
                                                periodic in Run

  QA Engineer (x1--2)          Mid-Senior       Full-time in Build/Launch

  Content Manager / Knowledge  Mid-Senior       Part-time in Build,
  Manager                                       full-time from Launch

  AI Engineer                  Senior           Full-time in Build/Launch

  Support Team                 Junior-Mid       Ramps at Launch, scales
                                                with usage
  ------------------------------------------------------------------------

**17. Cost & Complexity Comparison**

Bringing together the cost signals from Sections 3, 4, and 15 into one
relative view. Ratings are directional (High/Medium/Low), not budget
figures --- no formal costing exercise was commissioned for this
program.

  --------------------------------------------------------------------------------------------
  **Strategy**      **Upfront Cost** **Ongoing      **Complexity**   **Overall Fit**
                                     Cost**                          
  ----------------- ---------------- -------------- ---------------- -------------------------
  Custom Build on   Medium-High ---  Medium ---     Medium ---       Best --- the only option
  Azure             five phases of   usage-based    mitigated by the that fully delivers the
  (recommended)     design plus a    Azure/AI       Phase 5 pipeline AI-differentiated vision
                    15-role team     consumption,   and Phase 6 team 
                                     no platform    plan             
                                     license                         

  Microsoft Power   Low --- fast     Medium ---     Low initially,   Fallback only, if
  Pages             low-code MVP     per-user/app   rising sharply   timeline pressure
                                     licensing on   once AI/custom   overrides AI ambition
                                     top of Azure   workflows are    
                                                    added            

  Salesforce        High ---         High ---       High ---         Poor fit --- contradicts
  Experience Cloud  per-seat         ongoing        introduces a     the Section 15 hosting
                    licensing plus   per-seat cost, parallel         rationale
                    implementation   second vendor  identity/data    
                                     ecosystem      ecosystem to     
                                                    Azure/Entra ID   

  Enterprise CMS as High ---         High ---       High --- vendor  Poor fit --- pays for
  Portal            licensing plus   license        upgrade cadence  content/personalization
                    implementation   renewal,       plus a custom AI strength this program
                    partner          upgrade cycles bolt-on          doesn\'t need most
                                                    regardless       

  Pure Azure        Lower than       Lower than     Lowest of the    Leaves data residency
  hosting (no       Hybrid --- one   Hybrid         hosting options  unresolved (Section 15)
  Sudani Cloud      environment, not                                 
  segment)          two                                              

  Pure Sudani Cloud High hidden      Uncertain ---  Highest --- no   Not viable at this scope
  hosting           CAPEX (hardware, depends on     managed AI/PaaS  (Section 15)
                    AI compute       internal       equivalent       
                    build-out)       team\'s        exists           
                                     existing       internally today 
                                     capacity                        
  --------------------------------------------------------------------------------------------

**18. Risks & Mitigation Plan**

The single highest-priority risks pulled forward from every phase, in
one master register. Full per-domain detail remains in Phases 4, 5, 6,
7, and 8.

  ------------------------------------------------------------------------------------
  **Risk**            **Source    **Impact**             **Mitigation**
                      Phase**                            
  ------------------- ----------- ---------------------- -----------------------------
  Data residency /    Phase 4 §5, High --- could force a Legal/regulatory validation
  NTC telecom         Phase 7     late architecture      as an explicit Roadmap Stage
  regulation                      change                 1 pre-requisite, not a Stage
  unresolved before                                      4 afterthought
  go-live                                                

  AI hallucination or Phase 4     High --- undermines    Mandatory citation,
  ungrounded answers  §1.2, Phase the platform\'s core   groundedness monitoring,
  damaging trust      8 Stage 3   value proposition      human review gate on
                                                         customer-facing AI content

  Content readiness   Phase 8     Medium-High ---        Content authoring starts in
  lags technical      Stage 1     undermines pilot       parallel with development
  build, launching an             adoption               from week one
  empty portal                                           

  CRM/billing         Phase 7     Medium --- could delay Early API discovery spike
  integration more    §3.1, Phase Advanced Customer      before Stage 4 scope is
  complex than        8 Stage 4   Experience stage       committed
  assumed                                                

  Naming ambiguity    Carried     Medium ---             Resolve explicitly before any
  (\"Sudani           since Phase brand/communications   external circulation (Section
  Business\" vs.      2b          risk, not technical    20)
  \"Sudani Cloud\")                                      
  unresolved at                                          
  external launch                                        

  Prompt injection /  Phase 4     High --- customer PII  RBAC enforced at retrieval
  data exfiltration   §1.2        and competitive data   time, dedicated LLM red-team
  through the AI                  exposure               testing before each AI-facing
  assistant                                              launch

  Team                Phase 6     Medium --- could delay Begin recruiting for scarce
  hiring/onboarding               Stage 3 AI Enablement  specialist roles (AI
  lags the roadmap                specifically           Engineer) during Stage 1, not
  (esp. AI Engineer,                                     at the start of Stage 3
  Security Engineer)                                     

  Ambition for        Phase 8     Medium ---             Stage 5 explicitly gated on
  ecosystem/agentic   Stage 5     reputational/safety    Stages 1--4 success criteria,
  AI expansion                    risk if rushed         not a calendar date
  outpacing proven                                       
  platform maturity                                      
  ------------------------------------------------------------------------------------

**19. Implementation Roadmap**

Full detail in Phase 8. Summary: five stage-gated roadmap stages, each
earning the right to the next by proving its own success criteria with
real users rather than proceeding on a fixed calendar.

  ------------------------------------------------------------------------
  **Stage**          **Theme**            **Indicative   **Gate to Next
                                          Timing**       Stage**
  ------------------ -------------------- -------------- -----------------
  1\. MVP            Prove the core model Months 1--3    Active weekly
                     with a small pilot                  pilot usage +
                                                         zero critical
                                                         security findings

  2\. Core           Scale to full        Months 4--7    Passed DR test +
  Enterprise Portal  internal +                          accessibility
                     authenticated                       audit + zero
                     customer audience                   critical
                                                         customer-tier
                                                         vulns

  3\. AI Enablement  Introduce the AI/RAG Months 8--11   Groundedness
                     layer                               threshold met +
                                                         zero critical LLM
                                                         pentest findings

  4\. Advanced       Proposal generation, Months 12--16  Majority Sales
  Customer           personalization,                    adoption +
  Experience         partner access                      validated
                                                         CRM/billing data
                                                         accuracy

  5\. Digital        API/partner          Months 17+     Ongoing ---
  Ecosystem          ecosystem, BI,       (ongoing)      governed by ROI
  Expansion          governed agentic AI                 validation and
                                                         safety record
  ------------------------------------------------------------------------

**20. Final Recommended Approach**

Proceed with a custom-built experience and AI-orchestration layer on
Microsoft Azure, buying only the commodity layers (identity, CMS engine,
the LLM itself), hosted Azure-primary with a narrow Sudani Cloud
(internal) segment for data requiring in-country residency, delivered by
the fifteen-role team defined in Phase 6 through the five stage-gated
roadmap defined in Phase 8. This is not the fastest possible path to
something live, and it is not the cheapest --- it is the path that
actually delivers the AI-differentiated, enterprise-scale platform
described in the original brief, rather than a compromise that would
need to be substantially rebuilt the moment guided discovery, proposal
generation, or AI-assisted search were seriously attempted.

**Immediate Next Actions**

-   Run the current-state discovery workshop (Section 2.3) to validate
    assumptions before Roadmap Stage 1 formally begins.

-   Resolve the \"Sudani Business\" vs. \"Sudani Cloud\" naming question
    with brand/marketing stakeholders --- this has been carried as an
    open item since Phase 2b and should not reach Roadmap Stage 2\'s
    customer-facing launch unresolved.

-   Initiate legal/regulatory validation of NTC data-residency
    requirements in parallel with Stage 1, since it directly determines
    the final shape of the Section 15 hybrid hosting boundary.

-   Begin recruiting for the scarcest Phase 6 roles (AI Engineer,
    Security Engineer) immediately, given their multi-month lead time
    and their Stage 3 criticality.

-   Approve the Phase 6 governance layer (Product Owner, Program
    Manager, Solution Architect) as the first hires, since every
    subsequent recommendation in this report depends on that layer being
    in place to make ongoing trade-off decisions.

*This report closes the assessment phase of the program. Everything from
here is execution against the roadmap in Section 19 --- the
architecture, security model, delivery pipeline, organization, and
hosting strategy have each been independently stress-tested against
alternatives and against each other, and none of them changed the
others\' conclusions. That consistency across eight independent
assessments is the strongest available evidence that this is the right
direction to commit to.*
