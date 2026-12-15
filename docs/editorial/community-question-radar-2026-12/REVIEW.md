# Quality assessment and outstanding review

AI-assisted drafts. **No independent professional review and no fluent human-language review has taken place.** All five locales were drafted by AI. `sourceLocale` is zh-CN because the publishing pipeline expects it.

## Automated checks

| Check | Result |
|---|---|
| Draft validator: hashes, evidence and structure parity, sources, links, £ figures, form names, scripts, dates, worked examples | 6 tests pass. Four deliberate faults were each detected |
| Java import reader, canonical digest and GuideQualityGate | 25 of 25 accepted, no blocking findings or warnings (temporary local test, not committed) |
| Offline manifest pack and check | Both categories accepted. Archives not uploaded |
| Publisher test suite | 62 pass |
| Rendering in the current frontend at 320 px | 25 static and 25 app pages pass: canonical, hreflang, one H1, no overflow, Urdu RTL, no raw Markdown |

Parity checks compare structure and figures. They do not judge fluency or meaning. Urdu and Hindi screenshots were inspected for layout only.

## Second check, 1 December 2026

A primary-source pass found **two factual errors and several over-broad statements** in the court and parking drafts, after all automated checks had passed. They are corrected in all five locales. This shows the limit of the automated checks: they compare structure, figures and links. They cannot tell whether a figure is true.

[REVIEW-MATRIX.md](REVIEW-MATRIX.md) lists every claim for independent verification. Until that is complete, **both Guides are on hold**.

The first rendering run was also corrected: tables were not supported, so they became lists.

Category decision by the owner: `household-services` for parking and consumer rights.

## Third check, 1 December 2026

The same pass on the goods, energy and HMRC drafts found errors or material gaps in all three. They are corrected in all five locales, and the matrix now covers all five Guides. The added Urdu, Hindi and Chinese sentences are AI translations. They have not had a fluent human review.

## Independent review, 1 December 2026

88 confirmed, 11 wrong, 3 unclear. All 14 resolved in five locales and awaiting delta review. One of the errors (the £3,000 threshold) came from a GOV.UK page that differs from another HMRC page. The changed text is AI-written and AI-translated, with no professional or fluent human review.

## Review needed before publication

| Guide | Reviewer focus | Risk |
|---|---|---|
| Court claims and CCJ | Solicitor or debt adviser: reply periods by service type, set-aside grounds, fee, enforcement | **High: legal** |
| Private parking | Consumer or legal: keeper liability wording, appeal routes, Code status on the day | **High: legal, time-sensitive** |
| HMRC letters | Tax: matrix H12 (amended assessment), then 60 days, appeal and postponement | Medium: financial |
| Energy bills | Consumer: current licence text, Ombudsman periods on the day | Medium: financial, time-sensitive |
| Faulty goods | Consumer law: remedies, burden of proof, devolved limits | Medium: legal |
| All five | Fluent Urdu and Hindi readers; Traditional Chinese terms for Hong Kong and Taiwan readers | Required for a human-language claim |

No medical or immigration claims are made. Publish the parking, goods and court Guides together, because they link to each other. No release specification is included, so the publisher cannot select these drafts.
