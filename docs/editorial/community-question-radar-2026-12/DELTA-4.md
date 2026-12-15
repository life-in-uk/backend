# Minimal delta for Astra's P20 findings: private parking Code wording

These are the changes since `61984179775656dc6ef1e96a90aecf0ecd982f94`. Only the parking Guide changed:
- the Chinese duration wording in two bodies;
- one shared evidence locator in all five locales;
- the manifest hashes.

No heading, other passage, evidence statement, source, URL, access date or other Guide changed.

## Primary source (read 15 December 2026)

- [Code text, clause 19](https://www.gov.uk/government/publications/private-parking-code-of-practice/private-parking-code-of-practice): "iii) Circumstances where the parking charge should be reduced to £20 for a period of 14 days", and "Circumstances where reduced charge of £20 applies following first-stage appeal".
- [GOV.UK status notice](https://www.gov.uk/government/publications/private-parking-code-of-practice), updated 2 December 2026: "On 20 October 2026, this draft code was laid in Parliament … The code was then issued … The code will come into force on relevant land in England, Scotland and Wales on 21 December 2026."

## zh-CN body

```diff
- ……以及应在 14 天内减为 £20 的情形。
+ ……以及收费应减为 £20 并保持 14 天的情形。
```

## zh-TW body

```diff
- ……以及應在 14 天內減為 £20 的情形。
+ ……以及收費應減為 £20 並維持 14 天的情形。
```

## Evidence `code`, source `code-2`, locator: all five locales

```diff
- Details: issue and commencement on 21 December 2026
+ Details: laid 20 October 2026, then issued; commencement on 21 December 2026
```

## Integrity

| Locale | Raw SHA-256 | Canonical SHA-256 |
|---|---|---|
| en | 81fe43d6a92dffd564d7a3237ce6ededcd15c3d828099cb8966598f8354e43d6 | 815523550ae2b54970f1532cd76211f85bf836ffb3bb0f352ae5ec8c65737c3e |
| zh-CN | 5d3c6069db3658a1bd19321984458cb0bef7dcd86df03e1da485d52c122ae3fd | 07c2e76ba100a7849ea60468575f77c4542892106e9baa8fb09c4eda78c0f801 |
| zh-TW | 511c0646a1c806463f1d608aba9431a08227efba9b5b111c63a3fa76936ee607 | 1f0bf654307800cb78574c3e4c60b21542a245ec0fec944a8c46e235ba77ca73 |
| ur | 2c3278aaa14ff78f5856113dbafbc6326de4e254999f3c546d2af434ef24a614 | 14c783f0665a55a68f21e95c139a6460b45839dd43b09c68d0817ce1234d63bf |
| hi | a60945d2d771909a987a0ed04b423a37966a0b221ebc50cb08ab944befb35b5f | 0934408466cb87d9c588c2de87b2949dfc3f8bf1bb274245f3886bb0bcffc1ca |

## Checks

- Draft validator: OK.
- Java reader and quality gate, run as a temporary local test that is not committed: 25/25 accepted, 0 non-blocking findings. All five parking digests equal the manifest.
