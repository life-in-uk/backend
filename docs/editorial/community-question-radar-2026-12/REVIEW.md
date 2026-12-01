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

## Review needed before publication

| Guide | Reviewer focus | Risk |
|---|---|---|
| Court claims and CCJ | Solicitor or debt adviser: reply periods by service type, set-aside grounds, fee, enforcement | **High: legal** |
| Private parking | Consumer or legal: keeper liability wording, appeal routes, Code status on the day | **High: legal, time-sensitive** |
| HMRC letters | Tax: 60 days, appeal rights, postponement, collection conditions | Medium: financial |
| Energy bills | Consumer: back-billing example, Ombudsman periods on the day | Medium: financial, time-sensitive |
| Faulty goods | Consumer law: remedies, burden of proof, devolved limits | Medium: legal |
| All five | Fluent Urdu and Hindi readers; Traditional Chinese terms for Hong Kong and Taiwan readers | Required for a human-language claim |

No medical or immigration claims are made. Publish the parking, goods and court Guides together, because they link to each other. No release specification is included, so the publisher cannot select these drafts.
