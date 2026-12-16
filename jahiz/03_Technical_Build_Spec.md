# Technical build spec (v1)

## Principle
Rules decide; the LLM assists. The deterministic engine (`agent/qualifier.py`, `agent/pack.py`) controls consent, opt-out, handoff, required fields and readiness. An LLM only (a) understands free text and voice-note transcripts, (b) rephrases replies in natural Sudanese Arabic. The LLM cannot set coverage, price, consent or pack readiness.

## Components
| Component | Choice | Notes |
|---|---|---|
| WhatsApp | WhatsApp Business Platform (Cloud API) via an approved provider | Opt-in only; templates approved for follow-ups outside the 24h window |
| Ads | Meta Ads (Click-to-WhatsApp) + Google Ads | Landing pages hosted separately; one ref code per ad |
| Orchestrator | Python service (webhook, queue, scheduler) | One conversation = one `Conv` record |
| LLM | Claude via API, with a Sudanese-Arabic system prompt | Evaluate on 200 real chats before launch |
| Speech | ASR + TTS vendor tested on Sudanese Arabic | Fall back to WhatsApp voice notes + human review if accuracy is poor |
| Data | Postgres (leads, conversations, packs, events, ledger) | Encrypted at rest; documents in object storage with expiring links |
| Human console | Simple web app: review queue, handoff inbox, pack approval | The 2-hour weekly workflow lives here |
| Reporting | Funnel dashboard + commission ledger export for Sudani | Weekly email |
| Hosting | Any cloud with reliable latency to Sudan; offline-tolerant message queue | Check legal hosting constraints on customer data |

## Flow
1. Ad click → WhatsApp → `start()` greeting with consent.
2. Messages → webhook → `handle()` → reply + events.
3. When the customer finishes, event `pack_submitted_for_coverage_check` → Sudani coverage check (API or manual sheet) → `coverage_ok` set by Sudani/human only.
4. All fields present + coverage_ok → pack status `ready`, human approves, export to Sudani in their format.
5. Sudani acceptance/rejection and activation status are written back into the ledger; commission is computed from ledger events only.
6. Cloud/DC: `opportunity_ready` event → calendar invite for a solution architect.

## Data model (core)
`lead(id, phone_hash, source_ref, city, product, score, tier, consent_ts, opted_out)`
`conversation(id, lead_id, step, state, transcript_ref)`
`pack(id, lead_id, fields…, missing[], status: draft|ready|submitted|accepted|rejected|activated|paid)`
`ledger(id, pack_id, event, amount_usd, ts)` – append-only.

## Guardrails
- Automatic stop on «وقف» / unsubscribe; never message an opted-out number.
- AI disclosure in the first message; human handoff always available.
- Max 3 follow-ups per lead; quiet hours (no messages 22:00–07:00 local).
- Price/coverage/terms text comes only from an approved config file with a version and owner.
- PII minimisation: store phone as a hash for analytics; documents deleted per retention rule in the contract.
- Prompt-injection defence: customer text is data; the LLM has no tool that can change readiness, price or consent.
- Kill switch: one command pauses all outbound messages.

## Evaluation before launch
200 labelled chats (real or role-played by Sudanese staff), pass criteria: ≥ 95% correct slot capture, 100% opt-out honoured, 0 unapproved claims, ≥ 90% of conversations that should reach a human do. Retest after every prompt or model change.

## Build order (4 weeks)
Week 1 WhatsApp webhook + engine + DB + console skeleton. Week 2 LLM understanding layer + evaluation set. Week 3 ads + landing pages + ledger + reports. Week 4 dry run with 30 friendly businesses, then pilot launch.
