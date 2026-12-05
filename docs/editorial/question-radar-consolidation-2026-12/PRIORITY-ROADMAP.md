# Question Radar: priority roadmap

> **Updated 5 December 2026 (owner decision after PR #104).** Broad discovery is closed for this cycle; this backlog is the editorial planning baseline. QR-068 is a separate corrective batch (see [`QR-068-CORRECTION-PROPOSAL.md`](QR-068-CORRECTION-PROPOSAL.md)). The order of the next four items is set by the owner (see *Owner-set order* below). Targeted verification results are in [`EVIDENCE-VERIFICATION-2026-12-05.md`](EVIDENCE-VERIFICATION-2026-12-05.md).
>
> **Erratum.** The first version of this roadmap said `partner-visa-application-process` presents an expired BRP as an alternative proof of status "which GOV.UK does not support". That was wrong. The passage is an application evidence list, and it matches GOV.UK's family visa evidence page. No BRP passage is currently incorrect; four Guides become outdated after 31 December 2026.

5 December 2026. Based on [`CONSOLIDATED-BACKLOG.md`](CONSOLIDATED-BACKLOG.md) (76 unique items from 85 raw records). This is an editorial recommendation for owner review. It authorizes no drafting, staging or publication, and it does not change any publication gate.

Priority weighs real user impact, evidence strength, the size of the content gap and whether review is feasible. Evidence confidence is recorded separately for every item and is not inflated by priority.

## Production versus unpublished work

- **Production**: 81 published Guides (health 9, money 6, work visa 14, household services 8, renting 15, education 11, family visa 6, settlement 12). All coverage judgments refer to these.
- **University**: nine Guides exist only as local zh-CN drafts (`docs/editorial/university-applications-student-visas.md`). They are *not* production coverage. No backlog item depends on them. The eVisa item (QR-067) should link to the student eVisa steps once that series is published, not repeat them.
- **PR #98** (draft): five Round 1 Guides are drafted there (QR-001 to QR-005). Parking (QR-002) and court/CCJ (QR-003) are on hold for legal review. They stay on PR #98's own owner gate and are not part of the new batch.
- **F5**: the corrected bank-account Guide is accepted but not published. Items that touch it (QR-058, QR-063) wait for it.

## First editorial batch (original recommendation; order superseded by the owner-set order below, QR-068 now a separate corrective batch)

Small, high-impact, well-evidenced, with feasible review:

| Order | Item | Type | Why now | Evidence | Review |
|---|---|---|---|---|---|
| 1 | **QR-068** expired-BRP wording | Separate corrective batch | The rule ends on **31 December 2026**. Four Guides (20 locale variants) become outdated after that date; `settlement-documents-evidence` omits the general limit now. A wording valid before and after the date is proposed. | Rule verified on GOV.UK (5 Dec 2026) | Immigration adviser check of wording |
| 2 | **QR-073** "if you receive an NHS bill" | Improvement to `visiting-parents-healthcare-england` | Bills of £1,000 to £4,000 and a future visa risk; a strong gap in an existing Guide | High: 3 verified threads 2023–2025 (one with 254 replies), plus one older | NHS overseas-visitor charging specialist |
| 3 | **QR-012** water bills, meters and leaks | New Guide (household) | Practical, recurring, low legal risk, clear regulator routes | High: 3 verified threads, Sep–Nov 2026 | Standard editorial checks |
| 4 | **QR-009** flight cancellations, delays and booking-site failures | New Guide | Recurring, clear official rules (CAA, UK261) | High: 4 + 1 verified threads | Standard checks; **needs an owner decision on its section** (no current category fits) |
| 5 | **QR-067** eVisa troubleshooting | New Guide (evergreen) | Affects every non-British status holder; documented system errors and carrier refusals | Medium: indirect only (NGO reports, official error data); no verified user thread | Immigration adviser (OISC/IAA) review |

If capacity is limited, do 1 and 2 first: one is time-limited and the other improves an existing Guide.

## Owner-set order (5 December 2026)

After the QR-068 corrective batch, in this order. Drafting has **not** started.

| Order | Item | Type | Review |
|---|---|---|---|
| 1 | QR-012 water bills, meters and leaks | New Guide | Standard editorial checks |
| 2 | QR-009 flight disruption, cancellations and refunds | New Guide | Standard checks; placement below |
| 3 | QR-073 NHS bills received by visiting relatives | Improvement to `visiting-parents-healthcare-england` | NHS overseas-visitor charging specialist |
| 4 | QR-067 evergreen eVisa troubleshooting | New Guide | Immigration adviser (OISC/IAA) |

### QR-009 placement within Travel & Transport

- **Today:** the *Transport & Travel* navigation group holds one link, the `/travel` tools page (Underground, Roads, Rail). The frontend's Guide sections (`src/guides/domains.ts` on frontend main `fe7a6cc`) are health, family visa, money, work visa, settlement, renting, university, education and household services. There is no travel Guide section, so a travel Guide has no hub, route or sitemap entry to sit in.
- **Option A: a Travel Guide section under Transport & Travel** (recommended). It would hold QR-009 and later travel items: QR-024 Delay Repay, QR-046 hire-car damage, and possibly QR-070 foreign driving licences and QR-066 outbound travel. It keeps the existing navigation group and adds a hub next to the tools page. This needs frontend and backend work (section definition, hub page, navigation entry, SEO inventory, backend category), which is an engineering change for a separate owner decision before QR-009 can publish.
- **Option B: place QR-009 in an existing section.** Household services is the closest, but flights are not a household service, and the Guide would be hard to find from Transport & Travel. Not recommended.
- **Option C: link from the `/travel` page** to a Guide placed elsewhere. This keeps navigation consistent, but it depends on Option B's placement and adds tool-page copy.
- **Recommendation:** decide Option A before QR-009 is drafted. The draft itself does not depend on the placement.

## Owner decisions after PR #105 (5 December 2026)

Recorded as planning decisions. Nothing here authorizes drafting, engineering work, production writes or publication.

**QR-068 (expired-BRP wording): accepted for future editorial work, implementation on hold.**
- Scope: up to 20 locale variants in `partner-visa-application-process`, `settlement-after-ilr`, `settlement-documents-evidence` and `settlement-english-life-in-uk-test`, subject to exact passage-level verification on the day.
- Keep the distinction between **general proof of immigration status** (eVisa and share code) and **documents accepted as evidence for a specific application** (an expired BRP within the GOV.UK limit, where the route's page allows it).
- The conflict between GOV.UK sources on settlement evidence is **unresolved**. The long-residence page says an expired BRP "can be expired" with no limit; the general BRP page sets 24 months or 31 December 2026. It must not be silently removed or generalised; the adviser question in `QR-068-CORRECTION-PROPOSAL.md` stays open.
- Target: complete the controlled correction before **31 December 2026**, through the review and release procedure in the proposal, with separate owner authorization at each gate.

**Travel Guides section: supported in principle (product direction only).**
- A Travel Guides section is to sit alongside the existing live transport tools (`/travel`) under *Transport & Travel*.
- Prefer reuse of the existing Guide architecture. No new database structures, publishers or frontend infrastructure at this stage; engineering needs a separate authorization.
- Proposed placement:

| Item | Placement |
|---|---|
| QR-009 flight disruption, cancellations and refunds | First Guide in the future Travel Guides section |
| QR-070 driving in Great Britain on a foreign licence | Travel Guides section, within the GOV.UK rules verified on 5 December 2026 |

- Possible later items in the same section, not scheduled: QR-024 Delay Repay, QR-046 hire-car damage, QR-066 outbound travel.

**Question Radar implementation: paused** after this record. The next priority is the University independent editorial review.

## Next (after the first batch)

- **P2 QR-007** unpaid final wages, holiday pay and agency/umbrella pay (high evidence, high impact). Employment-law review. Pair later with **QR-074** (care workers on sponsored visas: travel time, short hours, safe reporting), which needs employment-law **and** immigration review.
- **P3** consumer, household and motoring items with good evidence: QR-010, QR-011, QR-013, QR-016, QR-021 (check the subscription-rules commencement first), QR-042, QR-047, QR-049.
- **P3 with specialist review**: QR-015 redundancy, QR-018 rent increases (new 2026 regime: housing law), QR-023 Universal Credit (benefits and NRPF), QR-025 recovery and bailiff letters, QR-031 notices of intended prosecution.
- **P2 (after verification)**: QR-069 no recourse to public funds now has three verified threads (2020–2023). Immigration and welfare review are required. **P3**: QR-071 childcare for visa holders (three verified threads, 2018–2024).

## Held by Money restrictions

These stay within the existing Money visibility and publication restrictions and are not scheduled: QR-006, QR-008, QR-019, QR-022, QR-026, QR-030, QR-032, QR-033, QR-036, QR-041, QR-043, QR-045, QR-058, QR-063, QR-064 and QR-075. Several are high impact (QR-006 debts not recognised, QR-008 unmanageable debt, QR-026 identity fraud, QR-063 frozen accounts and inbound family transfers). QR-064 (foreign income and FIG) and QR-075 (pensions when leaving the UK) need tax or pensions specialists.

## High-risk content: review requirements

| Area | Items | Required review |
|---|---|---|
| Immigration | QR-067, QR-068, QR-069, QR-072, QR-074 | Regulated immigration adviser (OISC/IAA); the editorial policy's referral rules apply |
| Employment law | QR-007, QR-015, QR-017, QR-074 | Employment-law review |
| NHS charging | QR-073 | NHS overseas-visitor charging specialist |
| Tax | QR-005, QR-064, QR-043, QR-045 | Tax adviser (Money hold except QR-005, which is on PR #98's gate) |
| Pensions | QR-075 | Regulated pensions review (Money hold) |
| Civil procedure, debt, housing | QR-002, QR-003, QR-008, QR-018, QR-025, QR-036 | Legal or debt-advice review |

No item has had fluent human-language review in any locale. That review is recommended before publication and must never be claimed.

## Evidence gaps worth closing

| Gap | Items affected | Would a targeted round help? |
|---|---|---|
| Immigration questions rested on unverified forum leads | QR-067, QR-069, QR-071, QR-072 | **Done (5 Dec 2026)**: ten threads verified; see EVIDENCE-VERIFICATION-2026-12-05.md. QR-069 and QR-071 evidence is older (2018–2023). |
| Foreign driving licences: which countries can exchange | QR-070 | **Done (5 Dec 2026)**: GOV.UK designated list (23) verified; mainland China, India, Pakistan, Bangladesh, Sri Lanka and Nepal cannot exchange; Hong Kong and Taiwan can, within 5 years. |
| Care-worker evidence is thin and mostly not visa-specific | QR-074 | **Somewhat**: union, Acas and enforcement-body reports would add indirect evidence; accessible forums are limited. |
| Hindi and Urdu community questions | All | **Unlikely** without a public, dated Q&A source that allows automated reading. None was found in Round 3. |
| Recency of the inbound-transfer and frozen-account evidence | QR-063 | **Low value** while Money is on hold. |
| Single-thread Round 1 items (deferred) | QR-014, QR-017, QR-020, QR-028, QR-034, QR-035, QR-037, QR-039, QR-040, QR-044, QR-048 | **Moderately**: a narrow MoneySavingExpert re-check could promote the strongest (QR-014 bank impersonation scams, QR-017 dismissal) if recurring threads exist. |

Broad discovery is closed for this cycle. Both targeted checks recommended earlier have been completed.
