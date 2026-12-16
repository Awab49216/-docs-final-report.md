# Pilot runbook, weekly operating rhythm and risks

## Pre-pilot checklist (nothing launches until all are ticked)
- [ ] Sudani management + compliance approval of your involvement (conflict of interest)
- [ ] Term sheet signed (pack definition, acceptance SLA, commission, attribution)
- [ ] Sudani price list and approved claim wording loaded into config
- [ ] Coverage check method agreed (API or daily sheet)
- [ ] WhatsApp Business account verified; message templates approved
- [ ] Native Sudanese review of all scripts; 200-chat evaluation passed
- [ ] Privacy notice on landing pages; retention rule set

## Pilot targets (FTTW, one zone, weeks 1–6)
| Metric | Target |
|---|---|
| WhatsApp conversations | 1,000 |
| Qualified leads | ≥ 15% of conversations |
| Packs submitted | ≥ 60 |
| Packs accepted by Sudani | ≥ 70% of submitted |
| Activated customers | ≥ 10 |
| Cost per activated customer | below the commission per customer |
| Opt-out rate | < 3% |
| Complaints | 0 unresolved |

Stop/adjust triggers: cost per conversation above 2× plan after week 2; acceptance below 50% after 20 packs (fix the pack definition, not the ads); any compliance complaint (pause outbound).

## Your weekly 2 hours
1. **Mon (30 min):** approve the week's ad budget and message batch; skim the dashboard.
2. **Wed (30 min):** review the 10 lowest-confidence conversations and the handoff inbox; correct the script if a pattern appears.
3. **Fri (60 min):** Sudani sync: accepted/rejected packs and reasons, activation status, commission ledger reconciliation.
Automatic alerts reach you only for: complaints, opt-out spikes, cost-per-lead spikes, Sudani rejection spikes.

## 30 / 60 / 90 days
- **Days 1–30:** terms, config, build, evaluation, dry run. Gate: all checklist items ticked.
- **Days 31–60:** FTTW pilot in one zone; fix funnel leaks weekly; add second zone if targets met.
- **Days 61–90:** add FTTH and mobile lines; start the cloud/datacenter outreach with a human architect; replace placeholder economics with measured data and re-run the model.

## Risk register
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Conflict of interest with your Sudani role | High if undisclosed | Severe | Written approval first; consider a different legal owner |
| Sudani rejects packs / slow acceptance | Medium | High | Written definition, SLA, weekly rejection review |
| Coverage data wrong → customers disappointed | Medium | High | Never promise coverage before Sudani check |
| Dialect/ASR errors | High at first | Medium | Text-first, human review, native testers |
| WhatsApp number banned | Medium | High | Opt-in only, quality ratings monitored, limits on volume |
| Single buyer dependency | High | High | Keep the model portable to other ISPs/telcos later |
| Customer data leakage | Low–Medium | Severe | Encryption, access control, retention limits |
| Connectivity/power outages in Sudan | High | Medium | Queueing, retries, off-hours handling |
| Payment delays or currency swings | Medium | High | FX clause, 30-day terms, working capital buffer |
| Misleading claims | Low | High | Approved-claims file only; human spot checks |

## Definition of done for the pilot
Ten activated customers with a full ledger trail, a measured funnel replacing the model placeholders, and a written decision (scale, adjust, or stop) based on cost per activated customer.
