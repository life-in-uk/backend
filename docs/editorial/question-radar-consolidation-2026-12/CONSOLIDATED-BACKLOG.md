# Question Radar: consolidated backlog

Consolidated 5 December 2026 from **85 raw records** (Round 1: 71, Round 2: 7, Round 3: 7) into **76 unique items**. Research only: no Guide is drafted, staged or published by this document. The machine-readable copy is [`backlog.json`](backlog.json) (CSV summary: [`backlog.csv`](backlog.csv)). Every raw record is accounted for in [`RECONCILIATION.md`](RECONCILIATION.md); every source URL is in [`EVIDENCE-INDEX.md`](EVIDENCE-INDEX.md); the original reports are preserved unchanged in [`sources/`](sources/).

## Rules

- **Evidence confidence** is about the evidence only. Round 1 and Round 3 threads were opened and read (date from the page). Three or more such threads: High; two: Medium; one: Low. Round 2 items rest on search-result leads whose dates were not verified, or on indirect signals (NGO reports, official data, news); their confidence says which.
- **User impact** is editorial. For Round 1 items it comes from the Round 1 practical-value score (/25): 23 or more High, 19 to 22 Medium, otherwise Low. Round 2 and Round 3 impacts are the judgments recorded in those reports.
- **Editorial priority** combines classification, impact, evidence, review feasibility and the Money restrictions. It is not a demand statistic. No search volumes are used or implied.
- **Classification**: Round 1 actions are kept, except (a) the merges Round 1 itself recorded (joint Guides), (b) the merges requested for consolidation (R3-4 into R1-13, R3-5 into R2-4, R3-6 into R1-67) and those Round 2 recorded (R2-4 with R1-52, R2-7 with R1-71), (c) a NEW item backed by a single verified thread becomes *Deferred or insufficient evidence*, and (d) R1-25 and R1-43 are policy or seasonal watches. R2-1 is split into an evergreen eVisa troubleshooting Guide and the time-limited expired-BRP reminder.
- **Money**: items whose natural home is the Money section (banking, credit, debt, tax, savings, pensions are noted separately) are marked *Money hold* and stay within the existing Money visibility and publication restrictions.
- **Coverage gaps for Round 1 items** are derived from the Round 1 coverage note (checked 1 December 2026 against the same 81 Guides) and must be rechecked at drafting.
- **Human-language review**: fluent review of all five locales has not been done for any item and must never be claimed.

## Totals

| Classification | Items |
|---|---|
| New Guide | 40 |
| Existing Guide improvement | 12 |
| Cross-linking opportunity | 1 |
| Policy watch or time-sensitive update | 3 |
| Duplicate or merged candidate | 7 |
| Deferred or insufficient evidence | 13 |
| **Total unique items** | **76** |

| Editorial priority | Items |
|---|---|
| In progress (PR #98 owner gate) | 5 |
| P1 (time-limited, before 31 Dec 2026) | 1 |
| P1 | 4 |
| P2 | 2 |
| P3 | 15 |
| P3 (verify evidence first) | 0 |
| P4 | 13 |
| Hold (Money restrictions) | 16 |
| Not scheduled | 20 |

## Summary table

| ID | Raw records | Classification | Priority | Evidence | Impact | Time | Money hold | Question |
|---|---|---|---|---|---|---|---|---|
| [QR-001](#qr-001) | R1-1 R1-4 | New Guide | In progress (PR #98 owner gate) | High | High | Evergreen | No | Faulty goods: seller refuses refund, repair or replacement (merged: Order never arrived or courier failed) |
| [QR-002](#qr-002) | R1-2 | New Guide | In progress (PR #98 owner gate) | High | High | Evergreen | No | Private parking charge received: pay, appeal or ignore? |
| [QR-003](#qr-003) | R1-3 R1-5 | New Guide | In progress (PR #98 owner gate) | High | High | Evergreen | No | Parking company has issued a county court claim (merged: CCJ found, often sent to an old address) |
| [QR-004](#qr-004) | R1-6 R1-11 | New Guide | In progress (PR #98 owner gate) | High | High | Evergreen | No | Wrong, missing, estimated or back-dated energy bill (merged: Energy Direct Debit raised sharply) |
| [QR-005](#qr-005) | R1-7 | New Guide | In progress (PR #98 owner gate) | High | High | Annual: P800/Simple Assessment season | Yes | HMRC P800 or Simple Assessment looks wrong or unexpected |
| [QR-006](#qr-006) | R1-8 | New Guide | Hold (Money restrictions) | High | High | Evergreen | Yes | Debt collector chasing a debt that is not yours or not recognised |
| [QR-007](#qr-007) | R1-9 R1-49 | New Guide | P2 | High | High | Evergreen | No | Final wages, holiday pay or hours not paid (merged: Umbrella or agency pay lower than quoted) |
| [QR-008](#qr-008) | R1-10 | New Guide | Hold (Money restrictions) | High | High | Evergreen | Yes | Debts unmanageable: which solution? |
| [QR-009](#qr-009) | R1-12 R1-35 | New Guide | P1 | High | Medium | Evergreen | No | Cancelled, delayed or denied-boarding flight: what to claim (merged: Booking site or airline failure: refund) |
| [QR-010](#qr-010) | R1-14 | New Guide | P3 | High | Medium | Evergreen | No | Bought from a misleading online shop or ad |
| [QR-011](#qr-011) | R1-15 | New Guide | P3 | High | Medium | Evergreen | No | Used car faulty after purchase or on finance |
| [QR-012](#qr-012) | R1-16 | New Guide | P1 | High | Medium | Evergreen | No | Water bill too high, meter, leak or wrong meter |
| [QR-013](#qr-013) | R1-17 | New Guide | P3 | High | Medium | Evergreen | No | Council or bus-lane PCN: challenge route |
| [QR-014](#qr-014) | R1-18 | Deferred or insufficient evidence | Not scheduled | Low | High | Evergreen | Yes | Sent money to a bank impersonation scam |
| [QR-015](#qr-015) | R1-19 | New Guide | P3 | Medium | High | Evergreen | No | Redundancy rights and tax |
| [QR-016](#qr-016) | R1-20 | New Guide | P3 | High | Medium | Evergreen | No | After a car accident: who to call, excess and premium |
| [QR-017](#qr-017) | R1-21 | Deferred or insufficient evidence | Not scheduled | Low | High | Evergreen | No | Dismissed or facing unfair treatment at work |
| [QR-018](#qr-018) | R1-22 | New Guide | P3 | Medium | High | High: new 2026 rent-increase regime | No | Large rent increase |
| [QR-019](#qr-019) | R1-23 | New Guide | Hold (Money restrictions) | Medium | Medium | Annual: tax year | Yes | High Income Child Benefit Charge |
| [QR-020](#qr-020) | R1-24 | Deferred or insufficient evidence | Not scheduled | Low | Medium | Evergreen | No | Probate timing |
| [QR-021](#qr-021) | R1-25 | Policy watch or time-sensitive update | P3 | High | Medium | High: DMCC Act subscription rules commencement to be checked | No | Cannot cancel or was signed up to a subscription |
| [QR-022](#qr-022) | R1-26 | New Guide | Hold (Money restrictions) | Medium | Medium | Evergreen | Yes | Tax on savings interest |
| [QR-023](#qr-023) | R1-27 | New Guide | P3 | Medium | High | Evergreen | No | Universal Credit stopped or details review |
| [QR-024](#qr-024) | R1-28 | New Guide | P4 | High | Low | Evergreen | No | Delay Repay refused or complicated |
| [QR-025](#qr-025) | R1-29 | New Guide | P3 | Medium | Medium | Evergreen | No | Letters threatening further recovery or bailiffs |
| [QR-026](#qr-026) | R1-30 | New Guide | Hold (Money restrictions) | High | High | Evergreen | Yes | Identity fraud or Cifas marker |
| [QR-027](#qr-027) | R1-31 | New Guide | P4 | Medium | Low | Evergreen | No | DBS checks, sharing results with an employer |
| [QR-028](#qr-028) | R1-32 | Deferred or insufficient evidence | Not scheduled | Low | Medium | Evergreen | No | Maternity Allowance or SMP |
| [QR-029](#qr-029) | R1-33 | Duplicate or merged candidate | Not scheduled | High | Medium | Evergreen | Yes | Chargeback or Section 75 refused by the bank |
| [QR-030](#qr-030) | R1-34 | New Guide | Hold (Money restrictions) | Medium | Low | Evergreen | Yes | Marriage Allowance |
| [QR-031](#qr-031) | R1-36 | New Guide | P3 | Medium | Medium | Evergreen | No | Notice of intended prosecution: wrong details |
| [QR-032](#qr-032) | R1-37 | New Guide | Hold (Money restrictions) | Medium | Medium | Evergreen | Yes | Voluntary National Insurance |
| [QR-033](#qr-033) | R1-38 | New Guide | Hold (Money restrictions) | Medium | Medium | Medium: Making Tax Digital phased start | Yes | Making Tax Digital for Income Tax |
| [QR-034](#qr-034) | R1-39 | Deferred or insufficient evidence | Not scheduled | Low | Low | Evergreen | No | Council Tax band challenge |
| [QR-035](#qr-035) | R1-40 | Deferred or insufficient evidence | Not scheduled | Low | Medium | Evergreen | No | Landlord's arrears figure is wrong |
| [QR-036](#qr-036) | R1-41 | New Guide | Hold (Money restrictions) | Medium | Low | Evergreen | Yes | Is an old debt too old to enforce? |
| [QR-037](#qr-037) | R1-42 | Deferred or insufficient evidence | Not scheduled | Low | Medium | Evergreen | No | PIP when losing a job |
| [QR-038](#qr-038) | R1-43 | Policy watch or time-sensitive update | P4 | Low | Medium | Seasonal: Warm Home Discount scheme year | No | Warm Home Discount letter and eligibility |
| [QR-039](#qr-039) | R1-44 | Deferred or insufficient evidence | Not scheduled | Low | Low | Evergreen | No | Lost driving licence and identity loop |
| [QR-040](#qr-040) | R1-45 | Deferred or insufficient evidence | Not scheduled | Low | Medium | Evergreen | No | Heat network tariff nearly doubles |
| [QR-041](#qr-041) | R1-46 | Existing Guide improvement | Hold (Money restrictions) | High | Medium | Evergreen | Yes | Wrong entry, default or missed payment on a credit file |
| [QR-042](#qr-042) | R1-47 | New Guide | P3 | High | Medium | Evergreen | No | Broadband down or far slower than sold |
| [QR-043](#qr-043) | R1-48 | New Guide | Hold (Money restrictions) | Medium | Low | Evergreen | Yes | CGT on a home, inherited or rented property |
| [QR-044](#qr-044) | R1-50 | Deferred or insufficient evidence | Not scheduled | Low | Medium | Evergreen | No | Does UC cover rent and service charge? |
| [QR-045](#qr-045) | R1-51 | Existing Guide improvement | Hold (Money restrictions) | Medium | Medium | Evergreen | Yes | Late Self Assessment penalty appeal |
| [QR-046](#qr-046) | R1-53 | New Guide | P4 | Medium | Low | Evergreen | No | Hire car damage claim |
| [QR-047](#qr-047) | R1-54 | Existing Guide improvement | P3 | Medium | Medium | Evergreen | No | Car insurance cancelled or stopped for no insurance |
| [QR-048](#qr-048) | R1-55 | Deferred or insufficient evidence | Not scheduled | Low | Low | Evergreen | Yes | First-time buyer mortgage route |
| [QR-049](#qr-049) | R1-56 | Existing Guide improvement | P3 | Medium | Medium | Evergreen | No | Prepayment meter: can I fix or switch, why a deposit? |
| [QR-050](#qr-050) | R1-57 | Existing Guide improvement | P4 | Medium | Low | Evergreen | No | Smart meter not recording or forced replacement |
| [QR-051](#qr-051) | R1-58 | Existing Guide improvement | P4 | Medium | Low | Evergreen | No | Council Tax on an empty or inherited home |
| [QR-052](#qr-052) | R1-59 | Duplicate or merged candidate | Not scheduled | Low | Medium | Evergreen | No | Deposit deductions after moving out |
| [QR-053](#qr-053) | R1-60 | Duplicate or merged candidate | Not scheduled | High | Low | Evergreen | No | Opening and final readings, switching when moving |
| [QR-054](#qr-054) | R1-61 | Duplicate or merged candidate | Not scheduled | Low | Medium | Evergreen | Yes | Wrong tax code |
| [QR-055](#qr-055) | R1-62 | New Guide | P4 | Medium | Low | Evergreen | No | Home insurance or subsidence claim problems |
| [QR-056](#qr-056) | R1-63 | Existing Guide improvement | P4 | High | Low | Evergreen | No | Leave broadband early or after a price rise |
| [QR-057](#qr-057) | R1-64 | Existing Guide improvement | P4 | High | Low | Evergreen | No | Broadband switch or cancellation goes wrong |
| [QR-058](#qr-058) | R1-65 | Existing Guide improvement | Hold (Money restrictions) | Medium | Low | Medium: after F5 bank-account Guide publication | Yes | Bank asks for more identity or address details |
| [QR-059](#qr-059) | R1-66 | Existing Guide improvement | P4 | Medium | Low | Evergreen | No | Disputed mobile contract or price rise |
| [QR-060](#qr-060) | R1-68 | Existing Guide improvement | P4 | Medium | Low | Evergreen | No | Inspections and unclear renting situations |
| [QR-061](#qr-061) | R1-69 | Duplicate or merged candidate | Not scheduled | High | Low | Evergreen | No | Keeping a mobile number fails |
| [QR-062](#qr-062) | R1-70 | Duplicate or merged candidate | Not scheduled | Low | Low | Evergreen | No | Student exemption and second homes |
| [QR-063](#qr-063) | R1-13 R3-4 | New Guide | Hold (Money restrictions) | High | High | Evergreen; coordinate with the F5 bank-account Guide | Yes | Bank account restricted or frozen without explanation (merged: A large transfer from family abroad was held or my account frozen for source-of-funds checks.) |
| [QR-064](#qr-064) | R2-4 R3-5 R1-52 | New Guide | Hold (Money restrictions) | Low | High | Medium: FIG regime from April 2025; four-year window per resident | Yes | Do I need to declare interest on savings I keep abroad, and should I claim the FIG regime as a new arrival? Includes HMRC letters about Indian NRE interest and tax after closing a foreign pension. |
| [QR-065](#qr-065) | R1-67 R3-6 | Duplicate or merged candidate | Not scheduled | High | Medium | Evergreen | Yes | Thin UK credit file / I am new to the UK and keep being refused credit cards. |
| [QR-066](#qr-066) | R2-7 R1-71 | Deferred or insufficient evidence | Not scheduled | Low | Low | High if pursued: Irish waiver arrangement said to end at the end of 2026 (unverified) | No | I hold a Chinese passport and a UK visa: can I travel to Ireland or Europe? / Do I need a visa or ETA to travel to France? |
| [QR-067](#qr-067) | R2-1 | New Guide | P1 | Medium (two verified user threads, 2024-2025, plus NGO reports and official error data) | High | Evergreen | No | My eVisa, share code or UKVI account does not work, or an airline will not accept my eVisa: how do I fix it? |
| [QR-068](#qr-068) | R2-1 | Policy watch or time-sensitive update | P1 (time-limited, before 31 Dec 2026) | Rule: High (GOV.UK wording fetched 5 Dec 2026). Demand: not measured | Medium (limited group) | Deadline: 31 December 2026 | No | My BRP has expired: can I still use it to reach my eVisa? |
| [QR-069](#qr-069) | R2-2 | New Guide | P2 | High by thread count (three verified threads, 2020-2023; none verified from 2025-2026) | High | Evergreen | No | Can I claim Child Benefit or other help on a visa with no recourse to public funds, and what if I claimed by mistake? |
| [QR-070](#qr-070) | R2-3 | New Guide | P4 | Low (one verified thread, 2018; Chinese-language guide articles). Rules verified on GOV.UK 5 Dec 2026 | Medium | Evergreen | No | Can I keep driving on my Chinese, Hong Kong or other foreign licence, and can I exchange it? |
| [QR-071](#qr-071) | R2-5 | New Guide | P3 | High by thread count (three verified threads, 2018-2024; older) | Medium | Evergreen | No | Can I get free childcare hours or Tax-Free Childcare on my visa? |
| [QR-072](#qr-072) | R2-6 | Deferred or insufficient evidence | Not scheduled | Low (one verified thread, 6 Nov 2026; news) | Medium | Medium: settlement reform | No | How do I apply for, extend or switch into the BN(O) visa, and what about my dependants? |
| [QR-073](#qr-073) | R3-1 | Existing Guide improvement | P1 | High | High | Evergreen | No | A relative visiting the UK received an NHS bill after A&E: what can we do? |
| [QR-074](#qr-074) | R3-2 | New Guide | P3 | Medium (two verified threads; one recent, visa status not stated) | High | Evergreen | No | I am a care worker on a sponsored visa: unpaid travel time and short hours. What can I do without risking my visa? |
| [QR-075](#qr-075) | R3-3 | New Guide | Hold (Money restrictions) | Medium (four verified 2025 threads; not newcomer-specific) | Medium | Evergreen | Yes | What happens to my workplace pension and State Pension if I leave the UK? |
| [QR-076](#qr-076) | R3-7 | Cross-linking opportunity | P4 | Low (one landlord-side thread, year not shown) | Low | Evergreen | No | My permission is time-limited: what does Right to Rent mean when it ends? |

## Items

### QR-001

- **Raw records**: R1-1, R1-4
- **Classification**: New Guide · **Status**: Drafted in PR #98 (draft; not merged)
- **Original user question**: Faulty goods: seller refuses refund, repair or replacement (merged: Order never arrived or courier failed)
- **Intended audience**: All consumers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692779/dishwasher-bought-in-may-repaired-once-already-now-what · Round 1 (opening post read)
  - 2026-11-23 · https://forums.moneysavingexpert.com/discussion/6691807/shower-gone-fault-in-under-a-year-where-do-i-stand-on-supplier-covering-the-plumber-s-labour-costs · Round 1 (opening post read)
  - 2026-11-23 · https://forums.moneysavingexpert.com/discussion/6691730/currys-faulty-dishwasher · Round 1 (opening post read)
  - 2026-11-14 · https://forums.moneysavingexpert.com/discussion/6690658/samsung-fridge-freezer · Round 1 (opening post read)
  - 2026-11-07 · https://forums.moneysavingexpert.com/discussion/6689806/returning-faulty-goods · Round 1 (opening post read)
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692654/online-retailer-missed-a-paid-for-delivery-date-then-ignored-my-follow-up-what-are-my-options · Round 1 (opening post read)
  - 2026-11-26 · https://forums.moneysavingexpert.com/discussion/6692206/failed-delivery-loss-of-income · Round 1 (opening post read)
  - 2026-11-19 · https://forums.moneysavingexpert.com/discussion/6691341/who-is-responsible-evri-or-retailer · Round 1 (opening post read)
  - 2026-11-17 · https://forums.moneysavingexpert.com/discussion/6691020/evri · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: In progress (PR #98 owner gate)
- **Official sources requiring verification**: Consumer Rights Act 2015, Citizens Advice, Business Companion
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-002

- **Raw records**: R1-2
- **Classification**: New Guide · **Status**: Drafted in PR #98; on hold pending legal review
- **Original user question**: Private parking charge received: pay, appeal or ignore?
- **Intended audience**: Drivers and registered keepers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692767/manchester-airport-parking · Round 1 (opening post read)
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692743/sip-parking-notice-to-keeper · Round 1 (opening post read)
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692733/pcn-hilton-garden-inn-lhr-t2 · Round 1 (opening post read)
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692619/whats-an-unfair-parking-fine · Round 1 (opening post read)
  - 2026-11-27 · https://forums.moneysavingexpert.com/discussion/6692331/appeal-against-pcn-from-parking-eye · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: In progress (PR #98 owner gate)
- **Official sources requiring verification**: GOV.UK, Citizens Advice, POFA 2012, POPLA/IAS
- **Specialist review**: legal (parking/POFA) · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-003

- **Raw records**: R1-3, R1-5
- **Classification**: New Guide · **Status**: Drafted in PR #98; on hold pending legal review
- **Original user question**: Parking company has issued a county court claim (merged: CCJ found, often sent to an old address)
- **Intended audience**: Drivers, people who moved
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692782/dcb-legal-claim-form-parking-eye-hospital-visitors-car-park · Round 1 (opening post read)
  - 2026-11-28 · https://forums.moneysavingexpert.com/discussion/6692472/dcb-legal-ecp-claim-form-2 · Round 1 (opening post read)
  - 2026-11-27 · https://forums.moneysavingexpert.com/discussion/6692372/smart-parking-claim-allocated-to-small-claims-what-do-i-need-to-send-by-the-4-december-deadline · Round 1 (opening post read)
  - 2026-11-23 · https://forums.moneysavingexpert.com/discussion/6691735/parkingeye-claim-form · Round 1 (opening post read)
  - 2026-11-20 · https://forums.moneysavingexpert.com/discussion/6691477/cel-ccj-set-aside-worth-pursuing · Round 1 (opening post read)
  - 2026-11-18 · https://forums.moneysavingexpert.com/discussion/6691199/ccj-dbsl-and-credit-problems · Round 1 (opening post read)
  - 2026-10-31 · https://forums.moneysavingexpert.com/discussion/6688781/ccj-sent-to-old-address-after-moving-to-scotland-advice-on-setting-aside · Round 1 (opening post read)
  - 2026-10-21 · https://forums.moneysavingexpert.com/discussion/6687616/requesting-advice-for-unexpected-ccj · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: In progress (PR #98 owner gate)
- **Official sources requiring verification**: GOV.UK, Civil Procedure Rules
- **Specialist review**: legal (civil procedure) · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-004

- **Raw records**: R1-6, R1-11
- **Classification**: New Guide · **Status**: Drafted in PR #98 (draft; not merged)
- **Original user question**: Wrong, missing, estimated or back-dated energy bill (merged: Energy Direct Debit raised sharply)
- **Intended audience**: Householders
- **Existing Guide coverage**: uk-energy-tariffs-switching (one sentence), renting-energy (set-up)
- **Unresolved content gap**: Existing content is partial: uk-energy-tariffs-switching (one sentence), renting-energy (set-up). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692659/reputable-legal-advice-on-potential-dispute-over-misregistered-gas-meter · Round 1 (opening post read)
  - 2026-11-26 · https://forums.moneysavingexpert.com/discussion/6692178/billed-for-a-faulty-meter · Round 1 (opening post read)
  - 2026-11-26 · https://forums.moneysavingexpert.com/discussion/6692156/octopus-energy-no-bill-for-electric · Round 1 (opening post read)
  - 2026-11-28 · https://forums.moneysavingexpert.com/discussion/6692510/british-gas-direct-debit-increase · Round 1 (opening post read)
  - 2026-11-27 · https://forums.moneysavingexpert.com/discussion/6692409/ovo-dd-sharp-rise · Round 1 (opening post read)
  - 2026-11-25 · https://forums.moneysavingexpert.com/discussion/6692064/huge-hike-in-direct-debit-by-british-gas · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: In progress (PR #98 owner gate)
- **Official sources requiring verification**: Ofgem, Citizens Advice, Energy Ombudsman
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-005

- **Raw records**: R1-7
- **Classification**: New Guide · **Status**: Drafted in PR #98 (draft; not merged)
- **Original user question**: HMRC P800 or Simple Assessment looks wrong or unexpected
- **Intended audience**: Employees, pensioners, savers
- **Existing Guide coverage**: uk-paye-tax-codes (refund signpost)
- **Unresolved content gap**: Existing content is partial: uk-paye-tax-codes (refund signpost). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-23 · https://forums.moneysavingexpert.com/discussion/6691761/pa302-hmrc-demanding-payment-advice · Round 1 (opening post read)
  - 2026-11-11 · https://forums.moneysavingexpert.com/discussion/6690202/received-p800-but-no-tax-code-notification · Round 1 (opening post read)
  - 2026-11-08 · https://forums.moneysavingexpert.com/discussion/6689901/another-simple-assessment-query · Round 1 (opening post read)
  - 2026-11-06 · https://forums.moneysavingexpert.com/discussion/6689634/simple-assessment-do-not-understand · Round 1 (opening post read)
  - 2026-10-19 · https://forums.moneysavingexpert.com/discussion/6687290/simple-assessment-thats-completely-wrong · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Annual: P800/Simple Assessment season
- **Editorial priority**: In progress (PR #98 owner gate) · **Money hold**
- **Official sources requiring verification**: GOV.UK / HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-006

- **Raw records**: R1-8
- **Classification**: New Guide · **Status**: NEW (batch 2)
- **Original user question**: Debt collector chasing a debt that is not yours or not recognised
- **Intended audience**: Newcomers, movers
- **Existing Guide coverage**: uk-credit-history (errors)
- **Unresolved content gap**: Existing content is partial: uk-credit-history (errors). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-18 · https://forums.moneysavingexpert.com/discussion/6691152/false-bill-from-thames-water-and-advantis · Round 1 (opening post read)
  - 2026-11-17 · https://forums.moneysavingexpert.com/discussion/6690981/moriarty-debt-not-in-my-name · Round 1 (opening post read)
  - 2026-09-19 · https://forums.moneysavingexpert.com/discussion/6683889/aci-debt-collection-obo-ee-chasing-an-account-that-wasnt-mine · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: Citizens Advice, FCA, National Debtline
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-007

- **Raw records**: R1-9, R1-49
- **Classification**: New Guide · **Status**: NEW (batch 2)
- **Original user question**: Final wages, holiday pay or hours not paid (merged: Umbrella or agency pay lower than quoted)
- **Intended audience**: Employees, agency and zero-hours workers
- **Existing Guide coverage**: uk-paye-tax-codes (deductions only)
- **Unresolved content gap**: Existing content is partial: uk-paye-tax-codes (deductions only). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-29 · https://forums.moneysavingexpert.com/discussion/6688526/holiday-pay-sick-leave · Round 1 (opening post read)
  - 2026-10-21 · https://forums.moneysavingexpert.com/discussion/6687499/underpaid-on-my-final-months-wage · Round 1 (opening post read)
  - 2026-09-29 · https://forums.moneysavingexpert.com/discussion/6684911/calculation-of-holiday-topup · Round 1 (opening post read)
  - 2026-09-15 · https://forums.moneysavingexpert.com/discussion/6683461/zero-hours-contract-entitled-to-pay-for-booked-shifts · Round 1 (opening post read)
  - 2026-11-27 · https://forums.moneysavingexpert.com/discussion/6692334/umbrella-company-vs-paye-hourly-rate-and-holiday-pay-confusion · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: P2
- **Official sources requiring verification**: Acas, GOV.UK
- **Specialist review**: employment law · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-008

- **Raw records**: R1-10
- **Classification**: New Guide · **Status**: NEW (specialist review)
- **Original user question**: Debts unmanageable: which solution?
- **Intended audience**: Households in debt
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692690/drowning-in-debt-each-month-not-sure-what-to-do · Round 1 (opening post read)
  - 2026-11-10 · https://forums.moneysavingexpert.com/discussion/6690122/struggling-with-debt · Round 1 (opening post read)
  - 2026-11-04 · https://forums.moneysavingexpert.com/discussion/6689383/debt-management-plan-help-so-worried-and-ashamed · Round 1 (opening post read)
  - 2026-11-01 · https://forums.moneysavingexpert.com/discussion/6688932/is-a-dro-an-option · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: MoneyHelper, StepChange, GOV.UK
- **Specialist review**: debt advice · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-009

- **Raw records**: R1-12, R1-35
- **Classification**: New Guide · **Status**: NEW (batch 2; needs a suitable category)
- **Original user question**: Cancelled, delayed or denied-boarding flight: what to claim (merged: Booking site or airline failure: refund)
- **Intended audience**: Travellers, visiting families
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-28 · https://forums.moneysavingexpert.com/discussion/6692432/hainan-airlines-cancelled-1-of-4-flights · Round 1 (opening post read)
  - 2026-10-31 · https://forums.moneysavingexpert.com/discussion/6688751/15-hour-ryanair-delay-with-3-kids-man-to-copenhagen · Round 1 (opening post read)
  - 2026-10-13 · https://forums.moneysavingexpert.com/discussion/6686660/easyjet-refused-to-provide-proof-of-denied-boarding-now-refusing-compensation · Round 1 (opening post read)
  - 2026-09-29 · https://forums.moneysavingexpert.com/discussion/6684917/ryanair-flight-compensation-am-i-entitled · Round 1 (opening post read)
  - 2026-10-19 · https://forums.moneysavingexpert.com/discussion/6687251/lastminute-com-i-left-it-to-the-last-minute-and-so-did-they · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P1
- **Official sources requiring verification**: CAA, UK261, Citizens Advice
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-010

- **Raw records**: R1-14
- **Classification**: New Guide · **Status**: NEW (batch 2)
- **Original user question**: Bought from a misleading online shop or ad
- **Intended audience**: All consumers
- **Existing Guide coverage**: sending-money-abroad (transfers)
- **Unresolved content gap**: Existing content is partial: sending-money-abroad (transfers). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692668/scamming-and-lack-of-fraud-teams-in-online-retail · Round 1 (opening post read)
  - 2026-11-28 · https://forums.moneysavingexpert.com/discussion/6692455/olyndra-london-warning · Round 1 (opening post read)
  - 2026-11-17 · https://forums.moneysavingexpert.com/discussion/6691013/items-bought-online-hugely-misrepresented · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: Citizens Advice, Report Fraud, banks
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-011

- **Raw records**: R1-15
- **Classification**: New Guide · **Status**: NEW (batch 3)
- **Original user question**: Used car faulty after purchase or on finance
- **Intended audience**: Car buyers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692673/faulty-car-on-finance-through-broker · Round 1 (opening post read)
  - 2026-11-18 · https://forums.moneysavingexpert.com/discussion/6691117/faulty-car-consumer-right-act-2015 · Round 1 (opening post read)
  - 2026-11-09 · https://forums.moneysavingexpert.com/discussion/6690004/pentagon-derby-sold-me-a-car-with-extensive-body-work-repair · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: Consumer Rights Act, Citizens Advice, FOS
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-012

- **Raw records**: R1-16
- **Classification**: New Guide · **Status**: NEW (batch 2)
- **Original user question**: Water bill too high, meter, leak or wrong meter
- **Intended audience**: Householders
- **Existing Guide coverage**: renting-water (set-up)
- **Unresolved content gap**: Existing content is partial: renting-water (set-up). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-17 · https://forums.moneysavingexpert.com/discussion/6690993/leak-after-thames-water-works-outside-house · Round 1 (opening post read)
  - 2026-11-11 · https://forums.moneysavingexpert.com/discussion/6690195/severn-trent-installed-a-meter-didnt-tell-us-and-increased-bill-by-114 · Round 1 (opening post read)
  - 2026-09-26 · https://forums.moneysavingexpert.com/discussion/6684605/southern-water-has-been-billing-me-for-he-wrong-meter · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P1
- **Official sources requiring verification**: Ofwat, CCW, Citizens Advice
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-013

- **Raw records**: R1-17
- **Classification**: New Guide · **Status**: NEW (batch 3)
- **Original user question**: Council or bus-lane PCN: challenge route
- **Intended audience**: Drivers
- **Existing Guide coverage**: None (signposted in parking draft)
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-14 · https://forums.moneysavingexpert.com/discussion/6690656/two-council-pcns-on-a-leased-car-total-motion-says-it-never-received-the-original-notices · Round 1 (opening post read)
  - 2026-10-05 · https://forums.moneysavingexpert.com/discussion/6685785/bexley-council-pcn-wrong-parking-permit · Round 1 (opening post read)
  - 2026-10-02 · https://forums.moneysavingexpert.com/discussion/6685335/council-pcn-issued-despite-full-payment-on-app · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK, tribunals
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-014

- **Raw records**: R1-18
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (batch 2)'
- **Original user question**: Sent money to a bank impersonation scam
- **Intended audience**: Bank customers
- **Existing Guide coverage**: sending-money-abroad (overseas)
- **Unresolved content gap**: Existing content is partial: sending-money-abroad (overseas). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-09 · https://forums.moneysavingexpert.com/discussion/6690015/caught-out-by-scammers · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled · **Money hold**
- **Official sources requiring verification**: PSR, FOS
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-015

- **Raw records**: R1-19
- **Classification**: New Guide · **Status**: NEW (specialist review)
- **Original user question**: Redundancy rights and tax
- **Intended audience**: Employees
- **Existing Guide coverage**: skilled-worker-job-loss (visa only)
- **Unresolved content gap**: Existing content is partial: skilled-worker-job-loss (visa only). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-18 · https://forums.moneysavingexpert.com/discussion/6691169/facing-redundancy-whilst-on-secondment-and-just-returned-from-maternity-leave · Round 1 (opening post read)
  - 2026-09-22 · https://forums.moneysavingexpert.com/discussion/6684159/voluntary-redundancy-and-anxiety · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: Acas, GOV.UK
- **Specialist review**: employment law · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-016

- **Raw records**: R1-20
- **Classification**: New Guide · **Status**: NEW (batch 3, planned slug exists)
- **Original user question**: After a car accident: who to call, excess and premium
- **Intended audience**: Drivers
- **Existing Guide coverage**: uk-car-insurance (before driving; accident Guide planned)
- **Unresolved content gap**: Existing content is partial: uk-car-insurance (before driving; accident Guide planned). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-28 · https://forums.moneysavingexpert.com/discussion/6692477/urgent-request-for-help-after-car-accident-no-liability-insurance-process-total-muddle · Round 1 (opening post read)
  - 2026-11-27 · https://forums.moneysavingexpert.com/discussion/6692342/amazon-hit-and-run-driver · Round 1 (opening post read)
  - 2026-11-16 · https://forums.moneysavingexpert.com/discussion/6690933/excess-withheld-following-no-fault-car-accident · Round 1 (opening post read)
  - 2026-10-31 · https://forums.moneysavingexpert.com/discussion/6688780/car-insurance-premium-rises-500-after-no-fault-accident · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK, FOS, MIB
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-017

- **Raw records**: R1-21
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (specialist review)'
- **Original user question**: Dismissed or facing unfair treatment at work
- **Intended audience**: Employees
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-09-21 · https://forums.moneysavingexpert.com/discussion/6684057/just-been-fired-advice-please · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: Acas, GOV.UK
- **Specialist review**: employment law · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-018

- **Raw records**: R1-22
- **Classification**: New Guide · **Status**: NEW (batch 2; new 2026 regime)
- **Original user question**: Large rent increase
- **Intended audience**: Tenants in England
- **Existing Guide coverage**: Tenancy agreement Guide (brief)
- **Unresolved content gap**: Existing content is partial: Tenancy agreement Guide (brief). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-11 · https://forums.moneysavingexpert.com/discussion/6686386/rent-increase-after-11-years-at-same-level · Round 1 (opening post read)
  - 2026-10-09 · https://forums.moneysavingexpert.com/discussion/6686202/30-rent-increase · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: High · **Time sensitivity**: High: new 2026 rent-increase regime
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK, First-tier Tribunal
- **Specialist review**: housing law · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-019

- **Raw records**: R1-23
- **Classification**: New Guide · **Status**: NEW (later)
- **Original user question**: High Income Child Benefit Charge
- **Intended audience**: Parents
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-18 · https://forums.moneysavingexpert.com/discussion/6687159/child-benefit-charge · Round 1 (opening post read)
  - 2026-09-15 · https://forums.moneysavingexpert.com/discussion/6683389/paying-back-child-benefit-and-tax-code · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Annual: tax year
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-020

- **Raw records**: R1-24
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (specialist review)'
- **Original user question**: Probate timing
- **Intended audience**: Bereaved families
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-26 · https://forums.moneysavingexpert.com/discussion/6692200/probate-timing · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: GOV.UK
- **Specialist review**: probate/legal · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-021

- **Raw records**: R1-25
- **Classification**: Policy watch or time-sensitive update · **Status**: NEW (batch 2; check commencement)
- **Original user question**: Cannot cancel or was signed up to a subscription
- **Intended audience**: All consumers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-15 · https://forums.moneysavingexpert.com/discussion/6690779/urgent-need-to-cancel-2-impossible-to-cancel-subscriptions · Round 1 (opening post read)
  - 2026-10-23 · https://forums.moneysavingexpert.com/discussion/6687806/linkedin-refusing-refund-for-annual-subscription-what-can-i-do · Round 1 (opening post read)
  - 2026-10-16 · https://forums.moneysavingexpert.com/discussion/6686986/complete-savings · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: High: DMCC Act subscription rules commencement to be checked
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK DMCC Act, Citizens Advice
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-022

- **Raw records**: R1-26
- **Classification**: New Guide · **Status**: NEW (planned)
- **Original user question**: Tax on savings interest
- **Intended audience**: Savers
- **Existing Guide coverage**: Planned in tax programme
- **Unresolved content gap**: Existing content is partial: Planned in tax programme. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-24 · https://forums.moneysavingexpert.com/discussion/6691914/income-tax-on-a-state-pensioners-savings-interest · Round 1 (opening post read)
  - 2026-11-13 · https://forums.moneysavingexpert.com/discussion/6690489/missing-bank-interest-on-p800 · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-023

- **Raw records**: R1-27
- **Classification**: New Guide · **Status**: NEW (specialist review; NRPF risk)
- **Original user question**: Universal Credit stopped or details review
- **Intended audience**: Claimants
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-15 · https://forums.moneysavingexpert.com/discussion/6690759/universal-credit-stopped · Round 1 (opening post read)
  - 2026-10-29 · https://forums.moneysavingexpert.com/discussion/6688582/universal-credit-check-and-confirm-your-details-advice-needed · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK, Citizens Advice
- **Specialist review**: welfare benefits and immigration (NRPF) · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-024

- **Raw records**: R1-28
- **Classification**: New Guide · **Status**: NEW (batch 2)
- **Original user question**: Delay Repay refused or complicated
- **Intended audience**: Rail users
- **Existing Guide coverage**: /travel rail tool only
- **Unresolved content gap**: Existing content is partial: /travel rail tool only. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-06 · https://forums.moneysavingexpert.com/discussion/6689640/delay-repay-woes · Round 1 (opening post read)
  - 2026-10-16 · https://forums.moneysavingexpert.com/discussion/6686950/train-cancelled-refund-refused · Round 1 (opening post read)
  - 2026-09-08 · https://forums.moneysavingexpert.com/discussion/6682653/northern-delay-repay-with-split-tickets-system-doesnt-let-me-pick-money · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: National Rail, Rail Ombudsman
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-025

- **Raw records**: R1-29
- **Classification**: New Guide · **Status**: NEW (batch 3)
- **Original user question**: Letters threatening further recovery or bailiffs
- **Intended audience**: People with debts
- **Existing Guide coverage**: CCJ draft section
- **Unresolved content gap**: Existing content is partial: CCJ draft section. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-17 · https://forums.moneysavingexpert.com/discussion/6691048/2-ccj-letters-from-dcbl · Round 1 (opening post read)
  - 2026-11-15 · https://forums.moneysavingexpert.com/discussion/6690787/further-recovery-action-help · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK, Citizens Advice
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-026

- **Raw records**: R1-30
- **Classification**: New Guide · **Status**: NEW (batch 3)
- **Original user question**: Identity fraud or Cifas marker
- **Intended audience**: Account applicants
- **Existing Guide coverage**: uk-credit-history (brief)
- **Unresolved content gap**: Existing content is partial: uk-credit-history (brief). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-18 · https://forums.moneysavingexpert.com/discussion/6691248/cifas-where-to-turn · Round 1 (opening post read)
  - 2026-10-16 · https://forums.moneysavingexpert.com/discussion/6686951/cifas-identity-theft-marker-still-unresolved-after-months-has-anyone-experienced-this · Round 1 (opening post read)
  - 2026-09-09 · https://forums.moneysavingexpert.com/discussion/6682777/jd-williams-account-created-under-my-name-fraud · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: Cifas, ICO, FOS
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-027

- **Raw records**: R1-31
- **Classification**: New Guide · **Status**: NEW (small)
- **Original user question**: DBS checks, sharing results with an employer
- **Intended audience**: Job applicants
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-23 · https://forums.moneysavingexpert.com/discussion/6687801/employment-dbs-checks · Round 1 (opening post read)
  - 2026-09-04 · https://forums.moneysavingexpert.com/discussion/6682144/cant-get-share-code-for-dbs-check · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: GOV.UK DBS
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-028

- **Raw records**: R1-32
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (specialist review)'
- **Original user question**: Maternity Allowance or SMP
- **Intended audience**: Pregnant workers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692732/maternity-allowance-v-stat-maternity-allowance · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: GOV.UK
- **Specialist review**: employment and benefits · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-029

- **Raw records**: R1-33
- **Classification**: Duplicate or merged candidate · **Status**: Covered: Staged uk-first-credit-card covers Section 75 (NO ACTION now: Money package is staged; section in faulty-goods)
- **Original user question**: Chargeback or Section 75 refused by the bank
- **Intended audience**: Card users
- **Existing Guide coverage**: Staged uk-first-credit-card covers Section 75
- **Unresolved content gap**: Existing content is partial: Staged uk-first-credit-card covers Section 75. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-17 · https://forums.moneysavingexpert.com/discussion/6691059/bon-charge-won-t-refund-barclaycard-have-told-me-where-to-go · Round 1 (opening post read)
  - 2026-10-08 · https://forums.moneysavingexpert.com/discussion/6686047/hsbc-refusing-visa-debit-chargeback-looking-for-advice-on-their-reason-for-refusing · Round 1 (opening post read)
  - 2026-09-29 · https://forums.moneysavingexpert.com/discussion/6684905/chargeback-for-invisalign-treatment-not-delievered · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled · **Money hold**
- **Official sources requiring verification**: FOS, Citizens Advice, Consumer Credit Act
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-030

- **Raw records**: R1-34
- **Classification**: New Guide · **Status**: NEW (small)
- **Original user question**: Marriage Allowance
- **Intended audience**: Couples
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-29 · https://forums.moneysavingexpert.com/discussion/6692531/marriage-tax-allowance · Round 1 (opening post read)
  - 2026-11-15 · https://forums.moneysavingexpert.com/discussion/6690760/using-my-spouses-unused-tax-allowance · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-031

- **Raw records**: R1-36
- **Classification**: New Guide · **Status**: NEW (specialist review)
- **Original user question**: Notice of intended prosecution: wrong details
- **Intended audience**: Drivers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-14 · https://forums.moneysavingexpert.com/discussion/6690688/multiple-copies-of-notice-of-intended-prosecution-with-identical-details · Round 1 (opening post read)
  - 2026-10-30 · https://forums.moneysavingexpert.com/discussion/6688688/speeding-fine-wrong-details · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK, police
- **Specialist review**: motoring law · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-032

- **Raw records**: R1-37
- **Classification**: New Guide · **Status**: NEW (later)
- **Original user question**: Voluntary National Insurance
- **Intended audience**: Workers, returners
- **Existing Guide coverage**: national-insurance-number (number only)
- **Unresolved content gap**: Existing content is partial: national-insurance-number (number only). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-24 · https://forums.moneysavingexpert.com/discussion/6691887/self-assessment-tax-return-and-voluntary-class-2-national-insurance · Round 1 (opening post read)
  - 2026-11-19 · https://forums.moneysavingexpert.com/discussion/6691340/extra-ni-contributions · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-033

- **Raw records**: R1-38
- **Classification**: New Guide · **Status**: NEW (planned area)
- **Original user question**: Making Tax Digital for Income Tax
- **Intended audience**: Sole traders, landlords
- **Existing Guide coverage**: uk-self-assessment (identifies route)
- **Unresolved content gap**: Existing content is partial: uk-self-assessment (identifies route). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-05 · https://forums.moneysavingexpert.com/discussion/6689493/mtd-as-a-sole-trader-and-a-landlord · Round 1 (opening post read)
  - 2026-08-07 · https://forums.moneysavingexpert.com/discussion/6679039/cant-register-with-making-tax-digital · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Medium: Making Tax Digital phased start
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-034

- **Raw records**: R1-39
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (small)'
- **Original user question**: Council Tax band challenge
- **Intended audience**: Householders
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-23 · https://forums.moneysavingexpert.com/discussion/6691784/council-tax-rebanding-with-no-similar-properties-nearby · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: VOA
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-035

- **Raw records**: R1-40
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (batch 3)'
- **Original user question**: Landlord's arrears figure is wrong
- **Intended audience**: Social and private tenants
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-13 · https://forums.moneysavingexpert.com/discussion/6690541/housing-association-pinnacle-claiming-2-750-rent-arrears · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: Shelter, Housing Ombudsman
- **Specialist review**: housing law · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-036

- **Raw records**: R1-41
- **Classification**: New Guide · **Status**: NEW (specialist review)
- **Original user question**: Is an old debt too old to enforce?
- **Intended audience**: People with old debts
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-12 · https://forums.moneysavingexpert.com/discussion/6690357/statute-barred · Round 1 (opening post read)
  - 2026-10-09 · https://forums.moneysavingexpert.com/discussion/6686177/self-managed-dmp-ongoing-cca-requests-received · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: Citizens Advice, National Debtline
- **Specialist review**: debt/limitation law · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-037

- **Raw records**: R1-42
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (specialist review)'
- **Original user question**: PIP when losing a job
- **Intended audience**: Disabled people
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-02 · https://forums.moneysavingexpert.com/discussion/6688938/pip-and-losing-job · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: GOV.UK
- **Specialist review**: welfare benefits · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-038

- **Raw records**: R1-43
- **Classification**: Policy watch or time-sensitive update · **Status**: NEW (seasonal)
- **Original user question**: Warm Home Discount letter and eligibility
- **Intended audience**: Low-income households
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-21 · https://forums.moneysavingexpert.com/discussion/6687572/recieved-warm-home-discount-scheme-letter-but-do-not-have-electricity-account · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Seasonal: Warm Home Discount scheme year
- **Editorial priority**: P4
- **Official sources requiring verification**: GOV.UK, suppliers
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-039

- **Raw records**: R1-44
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (small)'
- **Original user question**: Lost driving licence and identity loop
- **Intended audience**: Drivers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-17 · https://forums.moneysavingexpert.com/discussion/6690982/lost-driving-license-frustrating · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: DVLA
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-040

- **Raw records**: R1-45
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (later)'
- **Original user question**: Heat network tariff nearly doubles
- **Intended audience**: Flat residents
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-26 · https://forums.moneysavingexpert.com/discussion/6692182/southern-housing-watkins-energy-heat-network-tariff-has-nearly-doubled · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: Ofgem, Energy Ombudsman
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-041

- **Raw records**: R1-46
- **Classification**: Existing Guide improvement · **Status**: UPDATE (small)
- **Original user question**: Wrong entry, default or missed payment on a credit file
- **Intended audience**: Borrowers, renters
- **Existing Guide coverage**: uk-credit-history covers disputes
- **Unresolved content gap**: Existing content is partial: uk-credit-history covers disputes. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-25 · https://forums.moneysavingexpert.com/discussion/6692107/account-showing-as-in-default-even-though-i-made-an-arrangement · Round 1 (opening post read)
  - 2026-11-04 · https://forums.moneysavingexpert.com/discussion/6689328/vodafone-still-showing-on-my-credit-file · Round 1 (opening post read)
  - 2026-11-03 · https://forums.moneysavingexpert.com/discussion/6689117/compensation-for-distress-and-costs-caused-by-credit-file-mistake · Round 1 (opening post read)
  - 2026-10-20 · https://forums.moneysavingexpert.com/discussion/6687487/o2-have-damaged-my-credit-file-and-are-not-repairing-it-pls-help · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: ICO, credit reference agencies
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-042

- **Raw records**: R1-47
- **Classification**: New Guide · **Status**: NEW (planned slug exists)
- **Original user question**: Broadband down or far slower than sold
- **Intended audience**: Households
- **Existing Guide coverage**: uk-broadband-contracts, renting-broadband
- **Unresolved content gap**: Existing content is partial: uk-broadband-contracts, renting-broadband. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-24 · https://forums.moneysavingexpert.com/discussion/6691831/bt-internet-down-after-four-days-of-installation · Round 1 (opening post read)
  - 2026-11-23 · https://forums.moneysavingexpert.com/discussion/6691780/rise-full-fibre-broadband-problems · Round 1 (opening post read)
  - 2026-10-28 · https://forums.moneysavingexpert.com/discussion/6688444/3-5g-home-broadband-extremely-slow-any-tips-on-what-the-issue-might-be · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: Ofcom
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-043

- **Raw records**: R1-48
- **Classification**: New Guide · **Status**: NEW (planned)
- **Original user question**: CGT on a home, inherited or rented property
- **Intended audience**: Owners
- **Existing Guide coverage**: Planned in tax programme
- **Unresolved content gap**: Existing content is partial: Planned in tax programme. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-21 · https://forums.moneysavingexpert.com/discussion/6691591/capital-gains-buying-house-before-selling · Round 1 (opening post read)
  - 2026-11-10 · https://forums.moneysavingexpert.com/discussion/6690132/inherited-property-cgt · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-044

- **Raw records**: R1-50
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (specialist review)'
- **Original user question**: Does UC cover rent and service charge?
- **Intended audience**: Renters on UC
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-13 · https://forums.moneysavingexpert.com/discussion/6690556/private-renting-does-uc-housing-allowance-cover-rent-and-service-charges · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: GOV.UK
- **Specialist review**: welfare benefits · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-045

- **Raw records**: R1-51
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Late Self Assessment penalty appeal
- **Intended audience**: Self-employed
- **Existing Guide coverage**: uk-self-assessment
- **Unresolved content gap**: Existing content is partial: uk-self-assessment. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-12 · https://forums.moneysavingexpert.com/discussion/6690471/late-submission-how-to-appeal-penalties-1000-help · Round 1 (opening post read)
  - 2026-11-10 · https://forums.moneysavingexpert.com/discussion/6690096/self-assessment-mystery · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-046

- **Raw records**: R1-53
- **Classification**: New Guide · **Status**: NEW (later)
- **Original user question**: Hire car damage claim
- **Intended audience**: Travellers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-24 · https://forums.moneysavingexpert.com/discussion/6687975/car-hire-excess-claim-problem · Round 1 (opening post read)
  - 2026-09-08 · https://forums.moneysavingexpert.com/discussion/6682624/hertz-europe-mallorca-damage-fine · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: Citizens Advice, BVRLA
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-047

- **Raw records**: R1-54
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Car insurance cancelled or stopped for no insurance
- **Intended audience**: Drivers
- **Existing Guide coverage**: uk-car-insurance (brief)
- **Unresolved content gap**: Existing content is partial: uk-car-insurance (brief). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-11 · https://forums.moneysavingexpert.com/discussion/6690219/stopped-by-police-for-alleged-no-insurance-private-registration-changed-but-insurance-still-on-ori · Round 1 (opening post read)
  - 2026-10-26 · https://forums.moneysavingexpert.com/discussion/6688178/car-insurance-u-drive-watch-out-for-the-45-pre-start-cancellation-fee · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK, FOS
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-048

- **Raw records**: R1-55
- **Classification**: Deferred or insufficient evidence · **Status**: Single verified thread; Round 1 action was 'NEW (later; regulated topic)'
- **Original user question**: First-time buyer mortgage route
- **Intended audience**: Buyers
- **Existing Guide coverage**: None
- **Unresolved content gap**: No published Guide addresses this problem. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-31 · https://forums.moneysavingexpert.com/discussion/6688800/first-time-buyer-paye-direct-application-to-lender-or-mortgage-broker · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled · **Money hold**
- **Official sources requiring verification**: MoneyHelper, FCA
- **Specialist review**: regulated mortgage advice · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-049

- **Raw records**: R1-56
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Prepayment meter: can I fix or switch, why a deposit?
- **Intended audience**: Prepayment customers
- **Existing Guide coverage**: renting-energy (section)
- **Unresolved content gap**: Existing content is partial: renting-energy (section). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-12-01 · https://forums.moneysavingexpert.com/discussion/6692801/can-i-fix-if-im-currently-on-prepayment-meter · Round 1 (opening post read)
  - 2026-08-11 · https://forums.moneysavingexpert.com/discussion/6679459/fuse-energy-prepayment-400-required-to-switch · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: Ofgem
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-050

- **Raw records**: R1-57
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Smart meter not recording or forced replacement
- **Intended audience**: Householders
- **Existing Guide coverage**: renting-energy (section)
- **Unresolved content gap**: Existing content is partial: renting-energy (section). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-20 · https://forums.moneysavingexpert.com/discussion/6691396/eon-next-forcing-smart-meter · Round 1 (opening post read)
  - 2026-11-14 · https://forums.moneysavingexpert.com/discussion/6690685/smart-meter-fault-no-off-peak-readings · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: Ofgem, Citizens Advice
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-051

- **Raw records**: R1-58
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Council Tax on an empty or inherited home
- **Intended audience**: Owners, executors
- **Existing Guide coverage**: renting-council-tax (partial)
- **Unresolved content gap**: Existing content is partial: renting-council-tax (partial). The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-24 · https://forums.moneysavingexpert.com/discussion/6691899/council-tax-class-f-six-week-occupation-rule-england · Round 1 (opening post read)
  - 2026-10-12 · https://forums.moneysavingexpert.com/discussion/6686509/unoccupied-home-council-tax-bill · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: GOV.UK, councils
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-052

- **Raw records**: R1-59
- **Classification**: Duplicate or merged candidate · **Status**: Covered: renting-moving-out-deposit (NO ACTION)
- **Original user question**: Deposit deductions after moving out
- **Intended audience**: Tenants
- **Existing Guide coverage**: renting-moving-out-deposit
- **Unresolved content gap**: Existing content is partial: renting-moving-out-deposit. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-29 · https://forums.moneysavingexpert.com/discussion/6688575/problems-with-return-of-rental-deposit · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: Shelter, schemes
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-053

- **Raw records**: R1-60
- **Classification**: Duplicate or merged candidate · **Status**: Covered: renting-energy, moving-home checklist (NO ACTION)
- **Original user question**: Opening and final readings, switching when moving
- **Intended audience**: Movers
- **Existing Guide coverage**: renting-energy, moving-home checklist
- **Unresolved content gap**: Existing content is partial: renting-energy, moving-home checklist. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-30 · https://forums.moneysavingexpert.com/discussion/6692637/octopus-opening-readings · Round 1 (opening post read)
  - 2026-11-26 · https://forums.moneysavingexpert.com/discussion/6692268/fix-for-12-months-when-possibly-moving · Round 1 (opening post read)
  - 2026-11-26 · https://forums.moneysavingexpert.com/discussion/6692124/octopus-energy-fixed-rate-tariffs-with-exit-fees-and-moving-house · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: Ofgem
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-054

- **Raw records**: R1-61
- **Classification**: Duplicate or merged candidate · **Status**: Covered: uk-paye-tax-codes (NO ACTION)
- **Original user question**: Wrong tax code
- **Intended audience**: Employees
- **Existing Guide coverage**: uk-paye-tax-codes
- **Unresolved content gap**: Existing content is partial: uk-paye-tax-codes. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-30 · https://forums.moneysavingexpert.com/discussion/6688684/tax-code-change-due-to-untaxed-savings-interest-but-no-way-has-the-threshold-been-exceeded · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled · **Money hold**
- **Official sources requiring verification**: HMRC
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-055

- **Raw records**: R1-62
- **Classification**: New Guide · **Status**: NEW (planned slug exists)
- **Original user question**: Home insurance or subsidence claim problems
- **Intended audience**: Owners
- **Existing Guide coverage**: uk-home-insurance
- **Unresolved content gap**: Existing content is partial: uk-home-insurance. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-25 · https://forums.moneysavingexpert.com/discussion/6691935/subsidence-and-failure-to-investigate-correctly · Round 1 (opening post read)
  - 2026-10-31 · https://forums.moneysavingexpert.com/discussion/6688779/building-insurance-refused-as-their-structural-engineers-visit-how-common-is-this · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: FOS
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-056

- **Raw records**: R1-63
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Leave broadband early or after a price rise
- **Intended audience**: Households
- **Existing Guide coverage**: uk-broadband-contracts
- **Unresolved content gap**: Existing content is partial: uk-broadband-contracts. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-28 · https://forums.moneysavingexpert.com/discussion/6692493/can-i-leave-sky-bb-if-when-they-raise-their-price · Round 1 (opening post read)
  - 2026-11-25 · https://forums.moneysavingexpert.com/discussion/6692009/when-can-i-leave-sky-without-a-penalty · Round 1 (opening post read)
  - 2026-10-21 · https://forums.moneysavingexpert.com/discussion/6687633/leaving-cuckoo-early-question · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: Ofcom
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-057

- **Raw records**: R1-64
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Broadband switch or cancellation goes wrong
- **Intended audience**: Households
- **Existing Guide coverage**: uk-broadband-contracts
- **Unresolved content gap**: Existing content is partial: uk-broadband-contracts. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-24 · https://forums.moneysavingexpert.com/discussion/6691885/enforced-switch-from-plusnet-to-ee-due-not-getting-worse-broadband-speeds · Round 1 (opening post read)
  - 2026-11-13 · https://forums.moneysavingexpert.com/discussion/6690537/three-refusing-to-cancel-one-touch-switch-during-cooling-off-period · Round 1 (opening post read)
  - 2026-11-04 · https://forums.moneysavingexpert.com/discussion/6689364/moving-house-and-switching-provider-in-contract · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: Ofcom
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-058

- **Raw records**: R1-65
- **Classification**: Existing Guide improvement · **Status**: UPDATE after F5
- **Original user question**: Bank asks for more identity or address details
- **Intended audience**: Account holders
- **Existing Guide coverage**: open-uk-bank-account
- **Unresolved content gap**: Existing content is partial: open-uk-bank-account. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-21 · https://forums.moneysavingexpert.com/discussion/6691549/santander-bank-needing-more-details-captured-via-their-app-cdd · Round 1 (opening post read)
  - 2026-11-11 · https://forums.moneysavingexpert.com/discussion/6690196/bank-refusing-to-update-address-of-care-home-resident · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Medium: after F5 bank-account Guide publication
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: FCA, FOS
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-059

- **Raw records**: R1-66
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Disputed mobile contract or price rise
- **Intended audience**: Phone users
- **Existing Guide coverage**: uk-mobile-plans
- **Unresolved content gap**: Existing content is partial: uk-mobile-plans. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-11 · https://forums.moneysavingexpert.com/discussion/6690275/o2-virgin-media-mis-sold-contract-cancellation-nightmare · Round 1 (opening post read)
  - 2026-10-11 · https://forums.moneysavingexpert.com/discussion/6686405/massive-ee-price-increase-can-i-do-anything · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: Ofcom, Citizens Advice
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-060

- **Raw records**: R1-68
- **Classification**: Existing Guide improvement · **Status**: UPDATE
- **Original user question**: Inspections and unclear renting situations
- **Intended audience**: Tenants, landlords
- **Existing Guide coverage**: renting-repairs, renting-tenancy-agreement
- **Unresolved content gap**: Existing content is partial: renting-repairs, renting-tenancy-agreement. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-24 · https://forums.moneysavingexpert.com/discussion/6691819/any-obvious-issues-with-this-renting-situation · Round 1 (opening post read)
  - 2026-11-05 · https://forums.moneysavingexpert.com/discussion/6689417/how-often-is-too-often-for-an-inspection-when-renting · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: GOV.UK, Shelter
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-061

- **Raw records**: R1-69
- **Classification**: Duplicate or merged candidate · **Status**: Covered: uk-mobile-plans (NO ACTION)
- **Original user question**: Keeping a mobile number fails
- **Intended audience**: Phone users
- **Existing Guide coverage**: uk-mobile-plans
- **Unresolved content gap**: Existing content is partial: uk-mobile-plans. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-10-20 · https://forums.moneysavingexpert.com/discussion/6687391/using-a-new-sim-while-waiting-to-request-a-pac-after-switching-networks · Round 1 (opening post read)
  - 2026-09-22 · https://forums.moneysavingexpert.com/discussion/6684139/porting-issues-2-sims-with-same-number-on-different-networks · Round 1 (opening post read)
  - 2026-07-25 · https://forums.moneysavingexpert.com/discussion/6677617/sms-issues-after-port-to-spusu · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: Ofcom
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-062

- **Raw records**: R1-70
- **Classification**: Duplicate or merged candidate · **Status**: Covered: renting-council-tax (NO ACTION)
- **Original user question**: Student exemption and second homes
- **Intended audience**: Students, owners
- **Existing Guide coverage**: renting-council-tax
- **Unresolved content gap**: Existing content is partial: renting-council-tax. The problem itself is not answered. (Derived from the Round 1 coverage note; recheck at drafting.)
- **Direct user-question evidence** (opening post read):
  - 2026-11-24 · https://forums.moneysavingexpert.com/discussion/6691841/student-council-tax-exemption · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: GOV.UK
- **Specialist review**: None identified beyond standard editorial checks · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-063

- **Raw records**: R1-13, R3-4
- **Classification**: New Guide · **Status**: NEW (batch 2; coordinate with staged bank-account revision); Round 3 adds the inbound-transfer angle (2022-2023 threads)
- **Original user question**: Bank account restricted or frozen without explanation (merged: A large transfer from family abroad was held or my account frozen for source-of-funds checks.)
- **Intended audience**: Newcomers, transfer recipients; people receiving money from family abroad
- **Existing Guide coverage**: open-uk-bank-account (opening only; F5 staged); sending-money-abroad-safely covers outbound only
- **Unresolved content gap**: No Guide explains account restrictions, source-of-funds checks on inbound family transfers, timescales or complaints routes.
- **Direct user-question evidence** (opening post read):
  - 2026-11-15 · https://forums.moneysavingexpert.com/discussion/6690839/hsbc-has-frozen-all-my-accounts-without-explanation-has-anyone-experienced-this · Round 1 (opening post read)
  - 2026-11-04 · https://forums.moneysavingexpert.com/discussion/6689337/zopa-have-restricted-my-account · Round 1 (opening post read)
  - 2022-03-25 · https://forums.moneysavingexpert.com/discussion/6345265/money-transferred-from-pakistan-to-uk-for-house-deposit-query · Funds from Pakistan held for source checks; purchase fell through · Round 3 (opening post read)
  - 2023-03-22 · https://forums.moneysavingexpert.com/discussion/6434419/large-transfer-from-family-overseas · £250k gift from a parent-in-law abroad · Round 3 (opening post read)
  - 2022-08-12 · https://forums.moneysavingexpert.com/discussion/6379051/santander-froze-my-account-after-transferring-money-its-been-15-days · Account frozen after a large transfer in · Round 3 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen; coordinate with the F5 bank-account Guide
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: FOS, FCA, Citizens Advice; FCA; Financial Ombudsman Service; UK Finance on gifted deposits
- **Specialist review**: Financial services complaints accuracy check · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-064

- **Raw records**: R2-4, R3-5, R1-52
- **Classification**: New Guide · **Status**: Planned in the tax programme (Round 1 #52); Round 2 and Round 3 add scope
- **Original user question**: Do I need to declare interest on savings I keep abroad, and should I claim the FIG regime as a new arrival? Includes HMRC letters about Indian NRE interest and tax after closing a foreign pension.
- **Intended audience**: New UK residents with foreign income, savings or pensions
- **Existing Guide coverage**: uk-self-assessment-register-file-pay mentions foreign income twice; FIG regime not mentioned
- **Unresolved content gap**: No Guide covers declaring foreign savings interest, the FIG claim and its cost, nudge letters, or foreign pension withdrawals.
- **Direct user-question evidence** (opening post read):
  - 2022-10-11 · https://forums.moneysavingexpert.com/discussion/6393845/hmrc-foreign-income-letter · HMRC nudge letter about an NRE account funded by parental gifts · Round 3 (opening post read)
  - 2026-11-25 · https://forums.moneysavingexpert.com/discussion/6691983/tax-after-closing-foreign-pension · Round 1 (opening post read)
- **Indirect demand evidence**: ACCA worked example showing a FIG claim can cost the personal allowance; LITRG guidance
- **Official or indirect source URLs**: https://www.gov.uk/government/publications/foreign-income-and-gains-fig-regime-self-assessment-helpsheet-hs266/hs266-foreign-income-and-gains-fig-regime-2026 · https://www.gov.uk/hmrc-internal-manuals/residence-and-fig-regime-manual/rfig45100
- **Evidence confidence**: Low · **User impact**: High · **Time sensitivity**: Medium: FIG regime from April 2025; four-year window per resident
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: HMRC HS266; HMRC RFIG manual; GOV.UK tax on foreign income; double taxation conventions (UK-China, UK-India); HMRC
- **Specialist review**: Tax adviser review required · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-065

- **Raw records**: R1-67, R3-6
- **Classification**: Duplicate or merged candidate · **Status**: Round 1: NO ACTION (staged first-card Guide); Round 3 adds 2024-2025 evidence
- **Original user question**: Thin UK credit file / I am new to the UK and keep being refused credit cards.
- **Intended audience**: New arrivals
- **Existing Guide coverage**: uk-credit-history; staged first-card Guide; uk-credit-history-and-credit-score (one credit-card paragraph)
- **Unresolved content gap**: Covered in principle by uk-credit-history-and-credit-score and the staged first-credit-card Guide (Money, on hold). Reassess the credit-card refusal angle when Money resumes.
- **Direct user-question evidence** (opening post read):
  - 2026-11-13 · https://forums.moneysavingexpert.com/discussion/6690551/new-thin-credit-file-but-not-bad-credit-help · Round 1 (opening post read)
  - 2025-05-01 · https://forums.moneysavingexpert.com/discussion/6604599/new-to-the-uk-getting-a-credit-card · Moved to the UK August 2024, refused repeatedly · Round 3 (opening post read)
  - 2024-09-18 · https://forums.moneysavingexpert.com/discussion/6555000/recommend-a-credit-card-for-a-non-uk-citizen · Work-visa holder about one year in the UK · Round 3 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Not scheduled · **Money hold**
- **Official sources requiring verification**: FCA; credit reference agencies' statutory reports
- **Specialist review**: None identified · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-066

- **Raw records**: R2-7, R1-71
- **Classification**: Deferred or insufficient evidence · **Status**: Round 1: NO ACTION (outside scope); Round 2: low-medium
- **Original user question**: I hold a Chinese passport and a UK visa: can I travel to Ireland or Europe? / Do I need a visa or ETA to travel to France?
- **Intended audience**: UK residents travelling to Ireland or Europe on a non-UK passport
- **Existing Guide coverage**: No production Guide covers outbound travel
- **Unresolved content gap**: Outbound travel rules (Ireland, EU ETIAS/EES, France) are outside current sections.
- **Direct user-question evidence** (opening post read):
  - 2026-11-28 · https://bbs.fcgvisa.com/t/bivs-2026/71751 · 飞出国论坛: Chinese passport holders with a UK visa flying to Ireland; waiver without BIVS said to end at the end of 2026 (opening post read, no replies) · Round 2 (opening post read)
  - 2026-09-13 · https://forums.moneysavingexpert.com/discussion/6683128/can-someone-please-confirm-if-i-need-a-visa-eta · Round 1 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low · **User impact**: Low · **Time sensitivity**: High if pursued: Irish waiver arrangement said to end at the end of 2026 (unverified)
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: Irish Immigration Service (Short Stay Visa Waiver, BIVS); to be identified
- **Specialist review**: None identified · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-067

- **Raw records**: R2-1
- **Classification**: New Guide · **Status**: Split from R2-1 (evergreen part)
- **Original user question**: My eVisa, share code or UKVI account does not work, or an airline will not accept my eVisa: how do I fix it?
- **Intended audience**: All non-British visa and status holders
- **Existing Guide coverage**: eVisa mentioned in settlement-after-ilr, partner-visa-application-process, graduate-visa-uk, nhs-ihs-costs-england; no troubleshooting Guide
- **Unresolved content gap**: No task-based troubleshooting: share-code types, updating passport details, reporting an eVisa error, carrier refusals.
- **Direct user-question evidence** (opening post read):
  - 2025-01-15 · https://www.immigrationboards.com/viewtopic.php?f=3&t=352410&start=0 · ILR holder cannot add a passport to the UKVI account; asks whether to fix it before travelling or rely on share codes (6 posts) · Phase 4 (immigrationboards.com, opening post read 5 Dec 2026)
  - 2024-11-28 · https://www.immigrationboards.com/evisa-status-update-after-naturalisation-t351713.html · Newly naturalised, ILR BRP expiring December 2024: when does the eVisa change, could a return flight be refused (12 posts) · Phase 4 (immigrationboards.com, opening post read 5 Dec 2026)
- **Indirect demand evidence**: the3million eVisa problem reports 2026 Q1 (8 May 2026) and Q2 (3 Sep 2026); Home Office eVisa error-correction data (about 7,400 corrections a month, Sep 2025 to Apr 2026, as reported by Morgan Smith); ILPA and Computer Weekly reporting; immigrationboards.com moderator notice, 16 Jan 2026: ETA and boarding rules for British dual nationals from 25 Feb 2026 (15 posts; announcement, not a user question)
- **Official or indirect source URLs**: https://the3million.org.uk/sites/default/files/documents/t3m-report-evisa-problems-2026-Q2-03Sep2026..pdf · https://the3million.org.uk/sites/default/files/documents/t3m-report-evisa-problems-2026-Q1-08May2026.pdf · https://www.gov.uk/view-prove-immigration-status/get-share-code · https://www.gov.uk/biometric-residence-permits
- **Evidence confidence**: Medium (two verified user threads, 2024-2025, plus NGO reports and official error data) · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: P1
- **Official sources requiring verification**: GOV.UK get a share code; GOV.UK eVisa; GOV.UK BRPs; report an error with your eVisa; UKCISA eVisas
- **Specialist review**: Immigration adviser (OISC/IAA) review · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-068

- **Raw records**: R2-1
- **Classification**: Policy watch or time-sensitive update · **Status**: Split from R2-1 (time-limited part); scope corrected in Round 3
- **Original user question**: My BRP has expired: can I still use it to reach my eVisa?
- **Intended audience**: Only people who still rely on an expired BRP to sign in to their UKVI account, create one, or apply to extend
- **Existing Guide coverage**: Corrected 5 Dec 2026 (see QR-068-CORRECTION-PROPOSAL.md): four Guides mention the expired-BRP limit, each consistent with the GOV.UK page it cites: partner-visa-application-process (application evidence list, matching GOV.UK family visa 'provide information'), settlement-after-ilr, settlement-documents-evidence (no limit stated, matching GOV.UK long residence) and settlement-english-life-in-uk-test. None is currently incorrect; all four become outdated after 31 December 2026. The earlier note that partner-visa-application-process was unsupported by GOV.UK was wrong.
- **Unresolved content gap**: Verified scope (GOV.UK, 5 Dec 2026): an expired BRP can be used for 24 months after its printed expiry or until 31 December 2026, whichever is first, only to sign in and get a share code, create a UKVI account, or apply to extend. Not for travel. Does not apply to UK residence cards/BRCs (EUSS), which follow 'until it expires' and 'expired less than 5 years ago' rules. A time-proof wording for the four Guides is proposed in QR-068-CORRECTION-PROPOSAL.md.
- **Direct user-question evidence**: none verified
- **Indirect demand evidence**: none recorded
- **Official or indirect source URLs**: https://www.gov.uk/biometric-residence-permits · https://www.gov.uk/uk-residence-card/if-you-have-presettled-or-settled-status
- **Evidence confidence**: Rule: High (GOV.UK wording fetched 5 Dec 2026). Demand: not measured · **User impact**: Medium (limited group) · **Time sensitivity**: Deadline: 31 December 2026
- **Editorial priority**: P1 (time-limited, before 31 Dec 2026)
- **Official sources requiring verification**: GOV.UK biometric residence permits; GOV.UK UK residence cards; GOV.UK eVisa
- **Specialist review**: Immigration adviser check of wording · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: partner-visa-application-process; settlement-after-ilr; settlement-documents-evidence; settlement-english-life-in-uk-test; QR-067

### QR-069

- **Raw records**: R2-2
- **Classification**: New Guide · **Status**: Round 2 (preliminary); evidence verified in Phase 4, 5 Dec 2026
- **Original user question**: Can I claim Child Benefit or other help on a visa with no recourse to public funds, and what if I claimed by mistake?
- **Intended audience**: Visa holders with NRPF and mixed-status households
- **Existing Guide coverage**: 'public funds' named in 7 Guides but never explained; Child Benefit and childcare 0 mentions
- **Unresolved content gap**: No Guide explains what counts as a public fund, mixed-status households, or correcting a mistaken claim.
- **Direct user-question evidence** (opening post read):
  - 2023-01-09 · https://www.immigrationboards.com/mistakenly-applied-received-the-child-benefit-how-redo-t334754.html · Skilled Worker household received Child Benefit by mistake; how to repay without harming future applications (29 posts) · Phase 4 (opening post read)
  - 2021-10-21 · http://www.immigrationboards.com/claiming-benefits/child-benefit-on-skilled-worker-visa-t322134.html · Skilled Worker dependant filled in a Child Benefit form after a birth; HMRC said it is a public fund (7 posts) · Phase 4 (opening post read)
  - 2020-12-07 · https://www.immigrationboards.com/one-parent-ilr-and-the-other-tier-dependent-nrpf-child-benefit-hrs-childcare-t309614.html · One parent with ILR, partner and child on dependant visas: Child Benefit and 30 hours childcare (20 posts) · Phase 4 (opening post read)
- **Indirect demand evidence**: none recorded
- **Official or indirect source URLs**: https://assets.publishing.service.gov.uk/media/67e29cb074e40de685195b28/Public+funds.pdf · https://www.gov.uk/child-benefit-move-to-uk
- **Evidence confidence**: High by thread count (three verified threads, 2020-2023; none verified from 2025-2026) · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: P2
- **Official sources requiring verification**: Home Office public funds guidance; GOV.UK Child Benefit if you move to the UK; Immigration Rules (public funds definition)
- **Specialist review**: Immigration adviser (OISC/IAA) and welfare benefits review required · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-070

- **Raw records**: R2-3
- **Classification**: New Guide · **Status**: Round 2 (preliminary); evidence verified in Phase 4, 5 Dec 2026
- **Original user question**: Can I keep driving on my Chinese, Hong Kong or other foreign licence, and can I exchange it?
- **Intended audience**: Newcomers who drive, especially zh-CN and zh-TW readers
- **Existing Guide coverage**: 0 mentions of driving licences in production Guides
- **Unresolved content gap**: No Guide covers the 12-month rule, exchange eligibility or provisional licence and tests.
- **Direct user-question evidence** (opening post read):
  - 2018-08-18 · https://www.immigrationboards.com/newly-arrived-in-uk-general-how-to-queries-no-immigration-queries/uk-driving-liscence-t261899.html · Partner just arrived with a foreign licence: how to get a UK licence (5 posts) · Phase 4 (opening post read)
- **Indirect demand evidence**: Chinese-language 2026 driving-licence guide articles (chinesehub.uk, circle-vision.org)
- **Official or indirect source URLs**: https://www.gov.uk/exchange-foreign-driving-licence/y/no · https://www.gov.uk/exchange-foreign-driving-licence/y/yes/car-or-motorcycle/a-designated-country-or-territory-countries-or-territories-with-exchange-agreements-with-great-britain/hong-kong
- **Evidence confidence**: Low (one verified thread, 2018; Chinese-language guide articles). Rules verified on GOV.UK 5 Dec 2026 · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: GOV.UK exchange a non-GB driving licence; GOV.UK driving in GB on a non-GB licence; DVSA tests
- **Specialist review**: None beyond official-rule checks. GOV.UK (5 Dec 2026): 23 designated countries and territories, including Hong Kong and Taiwan, can exchange within 5 years of residence if the licence is valid; mainland China, India, Pakistan, Bangladesh, Sri Lanka and Nepal are not designated: drive 12 months, then provisional licence and both tests · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-071

- **Raw records**: R2-5
- **Classification**: New Guide · **Status**: Round 2 (preliminary); evidence verified in Phase 4, 5 Dec 2026
- **Original user question**: Can I get free childcare hours or Tax-Free Childcare on my visa?
- **Intended audience**: Working parents on visas
- **Existing Guide coverage**: 0 mentions of childcare in production Guides
- **Unresolved content gap**: No Guide covers childcare eligibility for visa holders.
- **Direct user-question evidence** (opening post read):
  - 2024-03-14 · https://forums.moneysavingexpert.com/discussion/6513186/2-year-childcare-eligibility-for-people-on-work-visa · Skilled Worker visa holder: is funded childcare for two-year-olds a public fund (MoneySavingExpert) · Phase 4 (opening post read)
  - 2020-12-07 · https://www.immigrationboards.com/one-parent-ilr-and-the-other-tier-dependent-nrpf-child-benefit-hrs-childcare-t309614.html · Mixed-status household asks about 30 hours childcare (shared with QR-069) · Phase 4 (opening post read)
  - 2018-11-01 · https://www.immigrationboards.com/claiming-benefits/is-tax-free-childcare-public-funds-t266954.html · Tier 2 holder with NRPF: is Tax-Free Childcare a public fund (12 posts) · Phase 4 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High by thread count (three verified threads, 2018-2024; older) · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK Childcare Choices; 30 hours free childcare; Tax-Free Childcare (not opened in Round 2)
- **Specialist review**: Childcare and immigration eligibility review · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-072

- **Raw records**: R2-6
- **Classification**: Deferred or insufficient evidence · **Status**: Round 2 (preliminary); evidence verified in Phase 4, 5 Dec 2026
- **Original user question**: How do I apply for, extend or switch into the BN(O) visa, and what about my dependants?
- **Intended audience**: Hong Kong BN(O) households (zh-TW readers)
- **Existing Guide coverage**: BN(O) settlement covered in settlement-other-routes section 4 and the Earned Settlement tracker (checked 15 Nov 2026); the visa stage is not covered
- **Unresolved content gap**: BN(O) visa application, extension and dependants not covered (settlement stage is covered).
- **Direct user-question evidence** (opening post read):
  - 2026-11-06 · https://www.immigrationboards.com/viewtopic.php?p=2210578 · Switched from Skilled Worker to BN(O): does the ILR clock reset (3 posts) · Phase 4 (opening post read)
- **Indirect demand evidence**: HKFP 4 Nov 2026 and SCMP reporting on the settlement exemption
- **Official or indirect source URLs**: https://www.gov.uk/british-national-overseas-bno-visa/settle-in-the-uk
- **Evidence confidence**: Low (one verified thread, 6 Nov 2026; news) · **User impact**: Medium · **Time sensitivity**: Medium: settlement reform
- **Editorial priority**: Not scheduled
- **Official sources requiring verification**: GOV.UK British National (Overseas) visa
- **Specialist review**: Immigration adviser review · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: see coverage

### QR-073

- **Raw records**: R3-1
- **Classification**: Existing Guide improvement · **Status**: Round 3
- **Original user question**: A relative visiting the UK received an NHS bill after A&E: what can we do?
- **Intended audience**: Families hosting visiting relatives
- **Existing Guide coverage**: visiting-parents-healthcare-england covers 150% charge, unpaid debt and the £500 rule (SUI 16.1); not how to handle a bill
- **Unresolved content gap**: No 'if you receive a bill' guidance: exempt A&E care versus chargeable admission, itemised bills, challenging a charge, payment plans, insurance claim deadlines.
- **Direct user-question evidence** (opening post read):
  - 2025-07-08 · https://forums.moneysavingexpert.com/discussion/6617040/overseas-visitor-charge-for-using-a-e · Visiting relative billed over £1,000 after A&E; family cannot afford it (10 pages) · Round 3 (opening post read)
  - 2024-08-13 · https://forums.moneysavingexpert.com/discussion/6547527/nhs-debt-unsure · £4,000 bill for a visiting relative after A&E and two nights; insurance claim window passed · Round 3 (opening post read)
  - 2023-11-17 · https://www.mumsnet.com/talk/cost_of_living/4944956-nhs-bill-for-ps1000 · Visiting 80-year-old father billed £1,000 after A&E (254 replies per metadata) · Round 3 (opening post read)
  - 2016-10-19 · https://www.mumsnet.com/talk/holidays/2759756-in-laws-visiting-us-in-uk-how-can-i-cover-medical-needs-insurance · Insurance for in-laws visiting from India (older) · Round 3 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: High · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: P1
- **Official sources requiring verification**: NHS (Charges to Overseas Visitors) Regulations 2015 as amended; DHSC overseas visitor charging guidance; Immigration Rules SUI 16.1
- **Specialist review**: NHS overseas-visitor charging specialist · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: visiting-parents-healthcare-england; visiting-family-uk-visitor-visa-eta

### QR-074

- **Raw records**: R3-2
- **Classification**: New Guide · **Status**: Round 3
- **Original user question**: I am a care worker on a sponsored visa: unpaid travel time and short hours. What can I do without risking my visa?
- **Intended audience**: Care workers on Skilled Worker or Health and Care visas
- **Existing Guide coverage**: adult-social-care-worker-sponsorship (checking a sponsor) and skilled-worker-job-loss-sponsorship-ends (losing sponsorship); pay and rights at work not covered
- **Unresolved content gap**: No Guide covers minimum wage including travel time, hours below the sponsored level, or raising problems safely.
- **Direct user-question evidence** (opening post read):
  - 2024-07-10 · https://forums.moneysavingexpert.com/discussion/6540269/helping-somebody-whose-employer-is-awful · Work-visa care worker; what can be done without endangering the visa · Round 3 (opening post read)
  - 2026-11-03 · https://www.mumsnet.com/talk/am_i_being_unreasonable/5595854-staff-being-taken-advantage-of-fed-up · Domiciliary care worker: back-to-back calls, no travel or break time; visa status not stated (42 replies) · Round 3 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium (two verified threads; one recent, visa status not stated) · **User impact**: High · **Time sensitivity**: Evergreen
- **Editorial priority**: P3
- **Official sources requiring verification**: GOV.UK National Minimum Wage and working time; HMRC NMW travel-time guidance; Home Office sponsor guidance; Acas
- **Specialist review**: Employment law and immigration (OISC/IAA) review · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: adult-social-care-worker-sponsorship; skilled-worker-job-loss-sponsorship-ends; QR items from R1-9, R1-21

### QR-075

- **Raw records**: R3-3
- **Classification**: New Guide · **Status**: Round 3
- **Original user question**: What happens to my workplace pension and State Pension if I leave the UK?
- **Intended audience**: Workers who may leave the UK
- **Existing Guide coverage**: Pensions mentioned only in passing; no pension Guide
- **Unresolved content gap**: No Guide on auto-enrolment, pensions when leaving the UK, State Pension abroad, frozen versus uprated pensions.
- **Direct user-question evidence** (opening post read):
  - 2025-01-15 · https://forums.moneysavingexpert.com/discussion/6580703/workplace-pensions-after-leaving-a-job-and-the-country · Leaving a UK job and the country: what to do with the workplace pension · Round 3 (opening post read)
  - 2025-02-17 · https://forums.moneysavingexpert.com/discussion/6588784/help-deciding-how-best-to-use-pension-options-international-citizen · Non-UK citizen with NI gaps planning a possible move abroad · Round 3 (opening post read)
  - 2025-07-03 · https://forums.moneysavingexpert.com/discussion/6616020/state-pension-in-2-countries · State Pensions from two countries · Round 3 (opening post read)
  - 2025-10-12 · https://forums.moneysavingexpert.com/discussion/6633912/deferring-pension-when-moving-abroad · Deferring the State Pension when moving outside the EU, CH, NZ or CA · Round 3 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Medium (four verified 2025 threads; not newcomer-specific) · **User impact**: Medium · **Time sensitivity**: Evergreen
- **Editorial priority**: Hold (Money restrictions) · **Money hold**
- **Official sources requiring verification**: GOV.UK workplace pensions; State Pension if you retire abroad; voluntary National Insurance; International Pension Centre; MoneyHelper; The Pensions Regulator
- **Specialist review**: Regulated pensions and tax review · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: national-insurance-number-newcomers; uk-paye-tax-codes-national-insurance; R1-37

### QR-076

- **Raw records**: R3-7
- **Classification**: Cross-linking opportunity · **Status**: Round 3 (lower-priority improvement plus cross-link)
- **Original user question**: My permission is time-limited: what does Right to Rent mean when it ends?
- **Intended audience**: Tenants with time-limited permission; landlords
- **Existing Guide coverage**: renting-referencing-checks explains the initial check only
- **Unresolved content gap**: Follow-up checks before permission ends, from the tenant side; link to eVisa share-code help.
- **Direct user-question evidence** (opening post read):
  - year not shown · https://forums.moneysavingexpert.com/discussion/6652111/right-to-rent · Landlord asks about letting to someone whose permission ends on a set date ('25 January', year not shown) · Round 3 (opening post read)
- **Indirect demand evidence**: none recorded
- **Evidence confidence**: Low (one landlord-side thread, year not shown) · **User impact**: Low · **Time sensitivity**: Evergreen
- **Editorial priority**: P4
- **Official sources requiring verification**: GOV.UK Right to Rent landlord guidance; GOV.UK prove your right to rent
- **Specialist review**: None identified · **Human-language review**: Fluent review of all five locales recommended before publication; not done; must not be claimed
- **Related Guides and candidates**: renting-referencing-checks; eVisa troubleshooting item

