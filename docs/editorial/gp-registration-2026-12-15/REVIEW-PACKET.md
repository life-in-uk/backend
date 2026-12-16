# GP registration in England · translation review request for Astra

**OWNER ACCEPTED — SOURCE LOCKED** on 15 December 2026. Simplified Chinese Markdown SHA-256 `94608e447fb048d4bd0300d1dffe1d0bf472b6e4605f2cc9ca401d5177f8d3ad`. GP-R2-01 to 03, child safeguards and NHS Number remain closed. Charging decision preserved. Review only the four translations and affected dependencies. No release approval.

Codex (the thread previously called Astra) wrote the original prototype, suggested corrections and prepared these four translations from the accepted text and live predecessors. Claude implemented the Chinese corrections. A separate AI reviewer assigned the Astra role returned GO for all four translations at `1148414dc2ec034a360dd945cde78b8555e10cd8`. One nonblocking Urdu punctuation observation led to a focused change. Please recheck only the four LTR isolate pairs (U+2066 and U+2069) outside the unmodified English quotations on Urdu lines 45–48 and their derived hashes. The author cannot supply that sign-off. AI checks provide no professional, clinical, legal or fluent-human approval.

## Compare the translations

The following files use matching article line numbers in their decoded content. Read the candidate against [the accepted source](registering-with-a-gp-england/zh-CN.json) and compare with the [archived predecessor drafts](../localization-f5/final-health-revision-proposals/registering-with-a-gp-england/). The five live digests matched those drafts under guide-content-v1 at preparation. The canonical hashes include metadata. Markdown hashes below cover only the UTF-8 content field.

| Locale | Candidate JSON | Markdown SHA-256 | Nonblank lines reused verbatim |
|---|---|---|---|
| zh-CN | [zh-CN.json](registering-with-a-gp-england/zh-CN.json) | `94608e447fb048d4bd0300d1dffe1d0bf472b6e4605f2cc9ca401d5177f8d3ad` | 47 |
| zh-TW | [zh-TW.json](registering-with-a-gp-england/zh-TW.json) | `1e922b7fae2b43cf71924e8fff8565bb8791004f1c19727593963431a2931b25` | 47 |
| en | [en.json](registering-with-a-gp-england/en.json) | `7de71601bb4e950570e20a7085418290b21debc6caf4d8aa659e5292be100b10` | 46 |
| ur | [ur.json](registering-with-a-gp-england/ur.json) | `53f15ea13f9ab7d6ed31e6b989255975ba0151f972965f119839aab508e0c4f3` | 46 |
| hi | [hi.json](registering-with-a-gp-england/hi.json) | `3ec0e388a6dc23aa91d3a2641b5fb4b461fbc513ea622539b16a443ed1e125fd` | 46 |

Original review scope follows for reference. Preserve the four decisions for unchanged bytes.

- Lines 5–21 replace the introductory material and checklist with England-only steps. Check the NHS finder, local ICB, missing proof safeguards, 999, 111 by telephone for under-fives, online assessment from five, separate child forms, optional red book and conditional document requests.
- Lines 41–48 include the Chinese NHS information link with an explicit language label in all variants. All four English reception scripts, including the Mandarin request, must match exactly. English needs no duplicate gloss. Check the three translated gloss sets including Urdu directionality.
- Lines 50–71 distinguish allocation from finding an existing NHS number and preserve ordinary refusal, written reasons, registration elsewhere, core hours, immediate care and the earlier ending. Charging guidance is limited to the described NHS GP care. Do not extend it to hospital services or prescriptions.
- Lines 73–81 use over 24 hours through exactly three months for ordinary applications. Paragraph 20(2) takes precedence over manual v7 §4.4.9. Keep 32E (over 24 hours) and 32G (at least 24 hours for the UK return period) distinct. No automatic entitlement to registration. Check the request requirement, holiday exclusions, 14 inclusive days, subsequent acceptance elsewhere as a temporary patient and the absence of an ordinary unregistered test here. Under 32E/G the later of refusal and actual arrival is day one. Check 32C(3) deemed return for qualifying family on first arrival, civil servants, accompanying family and exclusion of service alone.
- Lines 83–95 retain interpreting safeguards, response deadlines and same-day urgent action without guaranteeing an appointment or resolution. The old closing checklist has been superseded. Verify the linked sources list from line 97.
- Check the five updated or added evidence entries for children, number allocation, temporary duration, urgent routing and immediate care after temporary refusal. The three new sources are NHS 111, NHS 999 and GMS Part 1. Source names and locators follow the underlying references. All 22 anchors resolve to 20 entries backed by 15 sources.

## Release boundary

The candidate keeps the displayed date 2026-11-27. Apply the established publication-date policy at release. If any bytes change, rebuild and verify affected hashes before approval. Retain the original accepted source pin and earlier review evidence.

[Editorial manifest](registering-with-a-gp-england/EDITORIAL-MANIFEST.json) · [Replacement spec](../releases/gp-registration-replacement.json)

- Predecessor revision `218ba819-f626-40eb-a372-7134e552af4d`. Check all five pinned hashes again against live immediately before dispatch. Stop on drift.
- Release spec SHA-256 `694d6b904767c484ae785173671abe32ccae72514c4213d0339a5d0342240a0f`
- Unified manifest SHA-256 `cb2c7e13f00bd320b97d21f77d783537cb151ba70a8f6a27e5c2e8f67c064b00`
- ZIP SHA-256 `d0f6165a683908bd2d34ccaee5cd995c0bfe52e2585ca54cab66ba513f521ef4`

After review and owner acceptance of the release, use the existing protected **Publish reviewed guides** workflow on green main with mode `publish` and release_spec `docs/editorial/releases/gp-registration-replacement.json`. Verify the receipt, five public payloads, evidence and unchanged inventory. No dispatch from this PR.
