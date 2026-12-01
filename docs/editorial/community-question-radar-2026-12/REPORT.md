# Community Question Radar, December 2026

Research checked 1 December 2026. Status: **draft for owner review**. Nothing here is approved, staged or published.

Files: [candidates and full ranking](CANDIDATES.md) · [source checks](SOURCES.md) · [quality review](REVIEW.md) · [drafts](drafts) · [validator](validate-drafts.py)

## What was found

- **71 candidate problems**, supported by **163 public threads**. 160 started in the last 90 days. 51 candidates have two or more threads.
- 2,557 MoneySavingExpert threads with an ID dated from about 4 September 2026 were active in the boards sampled: 586 in parking tickets, 320 in energy, 170 in consumer rights, 90 in tax. These are board totals and include threads about other matters. They are not search volumes.
- Titles guided selection. For the cited threads, the opening post was retrieved and its first lines checked. Whole discussions were not read. No usernames, quotations or personal stories are stored.

## Sources used and not used

| Source | Decision |
|---|---|
| MoneySavingExpert forum | **Used.** robots.txt names Claude agents and allows search and AI input. One or two slow connections. |
| Reddit (all communities in the brief) | **Not accessed.** robots.txt disallows all automated access. |
| Mumsnet, Gransnet, AVForums, ExpatForum | **Not used.** Gransnet, AVForums and ExpatForum block Anthropic agents. Mumsnet's terms were not cleared. |
| LandlordZone, Immigration Boards, HMRC Community | **Not used.** Blocked or unavailable. |
| The Student Room, Scope, Digital Spy, LegalBeagles | Not needed. Candidates for the next round after a terms check. |
| Google suggestions and People Also Ask | **Not accessible** by a permitted route. A general web search returned no usable forum threads. |

**Bias.** One forum is the only demand source. It over-represents money, parking, energy and consumer disputes, and older established residents. It under-represents newcomers, immigration, private renting and healthcare. Absence here is not evidence of low demand.

## Ten strongest opportunities

Related candidates that answer one search intent are merged to avoid competing pages.

| Rank | Opportunity | Score | Why it deserves coverage | Status |
|---|---|---|---|---|
| 1 | Faulty goods and missing deliveries | 97 | Universal problem, strict 30-day and 6-month dates, no existing coverage | **Drafted** |
| 2 | Private parking charges | 94 | By far the busiest board, short appeal windows, new Code pending | **Drafted** |
| 3 | County court claims and CCJs | 93 | Missing a date can cause a judgment; follows from 2 and from moving home | **Drafted** |
| 4 | Energy bills, back bills and Direct Debits | 90 | Second busiest board; one existing sentence. Uses the slug already in the Household plan | **Drafted** |
| 5 | HMRC P800 and Simple Assessment | 89 | Letters arrive June to November; dated payment and challenge limits | **Drafted** |
| 6 | Debt collector chasing an unknown debt | 88 | Newcomers inherit previous occupiers' debts | Batch 2 |
| 7 | Unpaid final wages and holiday pay | 88 | High value, good official sources | Batch 2 |
| 8 | Unmanageable debt: choosing a solution | 87 | High harm. Needs specialist debt review first | Batch 2, review first |
| 9 | Flight cancelled or delayed | 86 | Common for readers with family abroad. Needs an agreed category | Batch 2 |
| 10 | Bank account frozen or restricted | 83 | Severe for newcomers. Coordinate with the staged bank-account revision | Batch 2 |

## Duplicate and cannibalisation check

All 81 live English Guides were searched in full, along with the repository drafts, the F5 and Money packages, the Household plan and the tax programme. None mentioned parking charges, court claims, set aside, P800, Simple Assessment, back-billing, the Consumer Rights Act or faulty goods. Boundaries:

- **Section 75:** the staged `uk-first-credit-card` owns it. The goods draft gives one step and does not link to unpublished content.
- **CCJ on a credit file:** `uk-credit-history-and-credit-score` owns reports. The court draft links to it.
- **Tariffs and account set-up:** the existing energy Guides own these. The new draft covers disputes only.
- **Payslips and codes:** `uk-paye-tax-codes-national-insurance` owns these.
- **Urgent dental, F5 batches and Money package:** unchanged.

## Found along the way (not changed here)

1. **Live defect.** Five live Guides contain Markdown tables, which the frontend does not render, so readers see raw pipes: `settlement-application-process`, `settlement-british-citizenship`, `settlement-earned-settlement-tracker`, `settlement-ilr-overview` and `skilled-worker-occupations-salary`. Checked in English on the public site, in the HTML for all five and in a browser for one.
2. **Category fit.** Parking and consumer rights use `household-services`, the closest of the nine supported categories. A dedicated category would need a separate architecture decision.

## Next batch

Debt letters for unknown debts, unpaid wages, rent increases under the 2026 regime, app scam refunds, flight disruption and Delay Repay. Before that, get demand evidence for newcomers from Search Console queries, on-site questions and permitted student or immigration forums. Refresh at publication if the parking Code has started.
