# QR-068: expired-BRP wording, correction proposal

5 December 2026. A proposal only. Nothing has been changed, staged or published. Locked content, production revisions and publication need a separate owner decision.

## Conclusion

- **No published passage is currently incorrect.** Each Guide that mentions an expired BRP matches the GOV.UK page it cites.
- **An earlier note was wrong.** Round 3 and PR #104 said `partner-visa-application-process` presented an expired BRP as proof of status contrary to GOV.UK. The passage is in the list of evidence for a visa application, and GOV.UK's family visa *Information and evidence you must provide* page gives the same option with the same limit. The backlog entry is corrected in this change.
- **Four Guides become outdated after 31 December 2026:** 20 locale variants, listed below.
- **One passage is incomplete now.** `settlement-documents-evidence` says an expired BRP "is fine" with no limit. That matches the GOV.UK long-residence page it cites, but not GOV.UK's general BRP rule, which applies a 24-month limit. GOV.UK is internally inconsistent here, so the wording needs an immigration adviser's view.

A wording that is correct both before and after 31 December is proposed below. A single correction release can therefore be prepared now, with no second edit on 1 January.

## Verified rules (GOV.UK, read 5 December 2026)

| Rule | GOV.UK wording (short quotes) | URL |
|---|---|---|
| Expired BRP: time limit | "You might be able to use your expired BRP for 24 months after the expiry date printed on the card, or until 31 December 2026 - whichever comes first." | https://www.gov.uk/biometric-residence-permits |
| Expired BRP: permitted uses | "You can only use it to:" sign in to view your eVisa and get a share code; create a UKVI account to get access to your eVisa; apply to extend your permission to stay in the UK | same |
| Everything else | "You can use your eVisa to prove your immigration status for any other reason." | same |
| Travel | "You must travel with a valid passport or travel document that you've added to your UKVI account." For a BRP or BRC that expired on or after 31 December 2024: "You will need an eVisa to demonstrate your permission to travel to the UK." | https://www.gov.uk/evisa/travel-with-evisa · https://www.gov.uk/guidance/indefinite-leave-to-remain-in-the-uk-your-rights-and-status (last updated 8 June 2026) |
| Proving status | "You can get a share code to prove your immigration status to people such as employers or landlords, or when you travel." A share code lasts 90 days. | https://www.gov.uk/view-prove-immigration-status |
| Family visa application evidence | Either a share code, or "your biometric residence permit (BRP) - you can use it for 24 months after the expiry date printed on your card or until 31 December 2026, whichever comes first" | https://www.gov.uk/uk-family-visa/provide-information |
| Long residence documents | "your biometric residence permit (BRP) if you have one - this can be expired" (no time limit stated) | https://www.gov.uk/long-residence/documents-you-must-provide |
| ILR guidance | "All BRPs are now expired. You can use it for 24 months after the expiry date printed on your card or until 31 December 2026, whichever comes first." "You should keep your expired BRP as it may help with future applications to stay in the UK." | https://www.gov.uk/guidance/indefinite-leave-to-remain-in-the-uk-your-rights-and-status |
| Life in the UK Test ID | If you do not have an eVisa: "biometric residence permit (BRP) or biometric residence card (BRC) - your test must be no later than 24 months after the expiry date printed on the card or before 31 December 2026, whichever comes first." | https://www.gov.uk/life-in-the-uk-test |
| Residence cards (BRCs) are different | "A UK residence card or BRC is different from a 'biometric residence permit' (BRP)." Usable "until it expires"; an expired card "less than 5 years ago" may help an EU Settlement Scheme application. No 31 December 2026 limit is stated for BRCs except in the Life in the UK Test ID rule. | https://www.gov.uk/uk-residence-card · https://www.gov.uk/uk-residence-card/if-you-have-presettled-or-settled-status |

No GOV.UK page showed a 'last updated' date except the ILR guidance. The ILR page's change history shows the BRP limit has changed before (18 months in March 2025, 24 months from 8 June 2026). Re-read the pages on the day of any correction.

## Search of all production content

All 81 Guides in all five locales (405 published variants) were downloaded read-only from the public API on 5 December 2026. Titles, summaries, bodies and evidence statements were searched for BRP terms in each script.

| Guide | Locales | Finding |
|---|---|---|
| `partner-visa-application-process` | all 5 | Correct now (matches the GOV.UK family visa page); outdated after 31 December 2026 |
| `settlement-after-ilr` | all 5 | Correct now (matches the ILR guidance); incomplete (does not name the three permitted uses or the travel rule); outdated after 31 December 2026 |
| `settlement-documents-evidence` | all 5 | Matches the cited long-residence page but omits the general 24-month / 31 December 2026 limit; becomes misleading after 31 December 2026 |
| `settlement-english-life-in-uk-test` | all 5 | Correct now (omits that BRCs are covered too); outdated after 31 December 2026 |
| `national-insurance-number-newcomers` | all 5 | Not affected: says an NI number may be printed on the back of a BRP (a fact about the card, not a use of it) |
| `open-uk-bank-account-new-arrival` | all 5, and the accepted F5 candidate | Not affected: reports one bank's own document list. Recheck that bank's list after 31 December 2026 |
| `registering-with-a-gp-england` | all 5 | Not affected: section heading only; the text says no document is needed |
| 10 other Guides | some locales | False matches: "biometrics", 居留许可 ("permission to stay"), etc. No BRP statement |

## Affected passages and proposed wording

Proposed English wording is below. The Chinese, Hindi and Urdu wording is an **unreviewed draft**: fluent human-language review is required and must not be claimed until done. Evidence statements that repeat the same facts need the same change.

### 1. `partner-visa-application-process`: section 3, "Information and documents to prepare"

Revision `64f435c9-fa54-4006-ba2c-326f68fe1c49` · updated 2026-11-15T20:44:59Z

| Locale | Content hash |
|---|---|
| en | `3b5cd183f3169926f6fbdb0ef2346b82be00a950c30e0ce3782e65ea5555c27f` |
| zh-CN | `d30875fc245d10a6077f8e07eaa85e1f1a561de2ad8806253709cc0b4fefe030` |
| zh-TW | `670ca4413b542cf4d587612ced4df39db50d3e0128dacb2a0b026edc332c00a9` |
| ur | `70aeab7b5800ec9b812cd35da06fdd9df448c81d5c1a4e1e9b1d19882f091820` |
| hi | `26d029cf041f4226104355c0dc426d9fdfc58f299aa1b93f1b4663076ea9c8e5` |

Current (en): "- If you have an eVisa, a **share code** for online proof of your status; or your BRP (usable for 24 months after the expiry date on the card, or until 31 December 2026, whichever comes first);"

Proposed (en): "- If you have an eVisa, a **share code** for online proof of your status. You can give your BRP instead only up to 24 months after the expiry date on the card or until 31 December 2026, whichever comes first; after that, use the share code;"

| Locale | Current | Proposed draft |
|---|---|---|
| zh-CN | 有 eVisa 的，准备在线身份证明的 **share code**；或者交 BRP（只能用到卡面到期日后 24 个月，或 2026 年 12 月 31 日，以较早者为准）； | 有 eVisa 的，准备在线身份证明的 **share code**。也可以改交 BRP，但只限卡面到期日后 24 个月内或 2026 年 12 月 31 日前（以较早者为准）；之后请用 share code； |
| zh-TW | 有 eVisa 的，準備線上身份證明的 **share code**；或者交 BRP（只能用到卡面到期日後 24 個月，或 2026 年 12 月 31 日，以較早者為準）； | 有 eVisa 的，準備線上身份證明的 **share code**。也可以改交 BRP，但只限卡面到期日後 24 個月內或 2026 年 12 月 31 日前（以較早者為準）；之後請用 share code； |
| ur | اگر آپ کے پاس eVisa ہے تو اپنی حیثیت کے آن لائن ثبوت کا **share code**؛ یا اپنا BRP (کارڈ پر درج میعاد ختم ہونے کے بعد 24 ماہ تک، یا 31 دسمبر 2026 تک، جو پہلے ہو، استعمال ہو سکتا ہے)؛ | اگر آپ کے پاس eVisa ہے تو اپنی حیثیت کے آن لائن ثبوت کا **share code**۔ اس کے بجائے BRP صرف کارڈ پر درج میعاد ختم ہونے کے 24 ماہ بعد تک یا 31 دسمبر 2026 تک، جو پہلے ہو، دیا جا سکتا ہے؛ اس کے بعد share code استعمال کریں؛ |
| hi | अगर आपके पास eVisa है, तो अपनी स्थिति के ऑनलाइन प्रमाण का **share code**; या अपना BRP (कार्ड पर छपी समाप्ति तारीख़ के बाद 24 महीने तक, या 31 दिसंबर 2026 तक, जो पहले हो, इस्तेमाल हो सकता है); | अगर आपके पास eVisa है, तो अपनी स्थिति के ऑनलाइन प्रमाण का **share code**। इसकी जगह BRP केवल कार्ड पर छपी समाप्ति तारीख़ के 24 महीने बाद तक या 31 दिसंबर 2026 तक, जो पहले हो, दिया जा सकता है; उसके बाद share code इस्तेमाल करें; |

### 2. `settlement-after-ilr`: section 2, "Proof of status: your eVisa"

Revision `88f4ebcd-df9b-428d-a1bb-9ac18a69f99b` · updated 2026-11-15T10:11:40Z

| Locale | Content hash |
|---|---|
| en | `d145f7eb2eba429e83eca0b251bf69ca8a01f2d9a0b2dc816e25274d08691298` |
| zh-CN | `1ad15214338747ce9de62cf521528063881f0e1e94484546a697b18947337b13` |
| zh-TW | `085d869367b6c66337934e2ebb9ac4af671395ded380394ee12c167a516bf093` |
| ur | `e8bb83caf1a55f7c6d8558e51eb9ec26554b6d9c475f089a026556c3f6c665a6` |
| hi | `d4d8e97390c5704918c512744b0735afc3e5d0f8447a18f80366c9fcd976c1bc` |

Current (en): "- All BRPs have now expired. **An expired BRP can only be used for up to 24 months after the expiry date on the card, and not after 31 December 2026** (whichever comes first);"

Proposed (en): "- All BRPs have now expired. **Up to 24 months after the expiry date on the card, and not after 31 December 2026** (whichever comes first), an expired BRP can only be used to sign in and view your eVisa or get a share code, to create a UKVI account, or to apply to extend your permission to stay. It cannot be used to travel. Use your eVisa for everything else. Keep the card: GOV.UK says it may help with future applications;"

| Locale | Proposed draft |
|---|---|
| zh-CN | BRP 已经全部过期。**在卡面到期日后 24 个月内、且不晚于 2026 年 12 月 31 日**（以较早者为准），过期的 BRP 只能用来登录查看 eVisa 或生成 share code、创建 UKVI 账户，或申请延长居留许可；不能用于出入境。其他场合都用 eVisa。请保留这张卡：GOV.UK 说它可能对以后的申请有帮助； |
| zh-TW | BRP 已經全部過期。**在卡面到期日後 24 個月內、且不晚於 2026 年 12 月 31 日**（以較早者為準），過期的 BRP 只能用來登入查看 eVisa 或產生 share code、建立 UKVI 帳戶，或申請延長居留許可；不能用於出入境。其他場合都用 eVisa。請保留這張卡：GOV.UK 表示它可能對日後的申請有幫助； |
| ur | تمام BRP اب ختم ہو چکے ہیں۔ **کارڈ پر درج تاریخِ اختتام کے 24 ماہ بعد تک، اور 31 دسمبر 2026 کے بعد نہیں** (جو پہلے آئے)، میعاد ختم شدہ BRP صرف eVisa دیکھنے یا share code لینے کے لیے سائن اِن کرنے، UKVI اکاؤنٹ بنانے، یا قیام میں توسیع کی درخواست کے لیے استعمال ہو سکتا ہے۔ اسے سفر کے لیے استعمال نہیں کیا جا سکتا۔ باقی ہر کام کے لیے eVisa استعمال کریں۔ کارڈ سنبھال کر رکھیں: GOV.UK کے مطابق یہ آئندہ درخواستوں میں مدد دے سکتا ہے؛ |
| hi | सभी BRP अब समाप्त हो चुके हैं। **कार्ड पर लिखी समाप्ति तारीख़ के 24 महीने बाद तक, और 31 दिसंबर 2026 के बाद नहीं** (जो पहले आए), समाप्त हो चुका BRP केवल eVisa देखने या share code पाने के लिए साइन इन करने, UKVI खाता बनाने, या रहने की अनुमति बढ़ाने के आवेदन के लिए इस्तेमाल हो सकता है। इसे यात्रा के लिए इस्तेमाल नहीं किया जा सकता। बाकी हर काम के लिए eVisa इस्तेमाल करें। कार्ड संभालकर रखें: GOV.UK के अनुसार यह आगे के आवेदनों में मदद कर सकता है; |

Evidence statement `brp`: add the three permitted uses and the travel rule. Add a second source: https://www.gov.uk/biometric-residence-permits.

### 3. `settlement-documents-evidence`: section 1, "What almost everyone needs", and the common-mistakes list

Revision `ddd39128-0b92-4ae0-9354-ee843991fee5` · updated 2026-11-15T10:01:39Z

| Locale | Content hash |
|---|---|
| en | `1cf40470c371b5184138739d2b3a70b99aefe3e6f3854e43c0b27b4b2f69beac` |
| zh-CN | `0c552319136842190b3e0b0f49cadd838e68e424255c98e5d7b2e75c4ae1fcb1` |
| zh-TW | `3d5ccb36ef5258ccd7bd98cf0179896e220d9fb75c776730101bd405ee441f51` |
| ur | `348632eedbfb959a3599d13b48716f76b46a754aa52f7b2a1cb68f7b17e90d6e` |
| hi | `11c7d27afe3ca653291f1f3fb54f7b5a9de9ce30ac4c59c1285a541c46220f1f` |

Current (en), item 2: "**Proof of status**: if you have a BRP, provide it (**an expired BRP is fine**); if you have an eVisa, provide online proof of status using a **share code**;"

Current (en), mistakes list: "**Assuming an expired BRP is useless**: you can still provide an expired BRP with your application."

Proposed (en), item 2: "**Proof of status**: if you have an eVisa, provide online proof of status using a **share code**. You can also provide your BRP, even if it has expired, but GOV.UK's general rule allows an expired BRP only up to 24 months after its expiry date or until 31 December 2026, whichever comes first; after that, use the share code;"

Proposed (en), mistakes list: "**Assuming an expired BRP is useless**: within the limit above you can still provide it with your application, and GOV.UK advises keeping it because it may help with future applications."

| Locale | Proposed draft, item 2 | Proposed draft, mistakes list |
|---|---|---|
| zh-CN | **身份证明**：有 eVisa 的，用 **share code** 提供在线身份证明。也可以提供 BRP，过期的也行，但按 GOV.UK 的一般规则，过期 BRP 只能用到卡面到期日后 24 个月或 2026 年 12 月 31 日（以较早者为准）；之后请用 share code； | **以为 BRP 过期就没用了**：在上述期限内，申请时仍可提供；GOV.UK 也建议保留，因为它可能对以后的申请有帮助。 |
| zh-TW | **身份證明**：有 eVisa 的，用 **share code** 提供線上身份證明。也可以提供 BRP，過期的也行，但依 GOV.UK 的一般規則，過期 BRP 只能用到卡面到期日後 24 個月或 2026 年 12 月 31 日（以較早者為準）；之後請用 share code； | **以為 BRP 過期就沒用了**：在上述期限內，申請時仍可提供；GOV.UK 也建議保留，因為它可能對日後的申請有幫助。 |
| ur | **حیثیت کا ثبوت**: اگر eVisa ہے تو **share code** کے ذریعے آن لائن حیثیت کا ثبوت دیں۔ آپ اپنا BRP بھی دے سکتے ہیں، چاہے اس کی میعاد ختم ہو چکی ہو، لیکن GOV.UK کے عام اصول کے مطابق میعاد ختم شدہ BRP صرف میعاد ختم ہونے کے 24 ماہ بعد تک یا 31 دسمبر 2026 تک، جو پہلے ہو، استعمال ہو سکتا ہے؛ اس کے بعد share code استعمال کریں؛ | **یہ سمجھنا کہ میعاد ختم شدہ BRP بیکار ہے**: اوپر دی گئی حد کے اندر آپ اسے درخواست کے ساتھ دے سکتے ہیں، اور GOV.UK اسے سنبھال کر رکھنے کا مشورہ دیتا ہے کیونکہ یہ آئندہ درخواستوں میں مدد دے سکتا ہے۔ |
| hi | **स्थिति का प्रमाण**: अगर eVisa है तो **share code** से ऑनलाइन स्थिति का प्रमाण दें। आप अपना BRP भी दे सकते हैं, चाहे वह समाप्त हो चुका हो, लेकिन GOV.UK के सामान्य नियम के अनुसार समाप्त हो चुका BRP केवल समाप्ति के 24 महीने बाद तक या 31 दिसंबर 2026 तक, जो पहले हो, इस्तेमाल हो सकता है; उसके बाद share code इस्तेमाल करें; | **यह मानना कि समाप्त हो चुका BRP बेकार है**: ऊपर दी गई सीमा के भीतर आप इसे आवेदन के साथ दे सकते हैं, और GOV.UK इसे संभालकर रखने की सलाह देता है क्योंकि यह आगे के आवेदनों में मदद कर सकता है। |

Evidence statement `brp-evisa`: add the general limit. Add sources: https://www.gov.uk/biometric-residence-permits and the ILR guidance.

**Adviser question:** GOV.UK's long-residence page says an expired BRP "can be expired" without a limit. Should the Guide follow the general 24-month / 31 December rule, as proposed, or the route page?

### 4. `settlement-english-life-in-uk-test`: section 5, "Taking the Life in the UK Test"

Revision `f4c44c32-a754-4696-b825-92411a4732ae` · updated 2026-11-15T10:00:14Z

| Locale | Content hash |
|---|---|
| en | `a990500865d4b2c0f764f82f24333815fc7b2614132bf02a1ee5f7813cba4a28` |
| zh-CN | `538bd2d164a3465b1be7701088b0f06bc401aaeae6b8254dd85046a1353b0f16` |
| zh-TW | `1a9010bbbfc70cd22568984ec99c78eca7113138fa713586f70640b0a321d751` |
| ur | `cef7630afbe50ac0d00dc7e8ea5306bc3dccd2137dccc52bdf44aee12ef97676` |
| hi | `0aaa94b31b6cb1da5eb81c995db4035ac9c3c66c8c07e49cc6d35efe396e12d3` |

Current (en): "... if you have an eVisa you should book with a share code; a BRP can only be used up to 24 months after its expiry date or until 31 December 2026, whichever is earlier; ..."

Proposed (en): "... if you have an eVisa you should book with a share code; if you do not, a BRP or BRC can be used only if your test is no later than 24 months after the expiry date on the card and before 31 December 2026; ..."

| Locale | Proposed draft (replacement clause) |
|---|---|
| zh-CN | 没有 eVisa 的，只有考试日期不晚于卡面到期日后 24 个月、且在 2026 年 12 月 31 日之前，才能用 BRP 或 BRC； |
| zh-TW | 沒有 eVisa 的，只有考試日期不晚於卡面到期日後 24 個月、且在 2026 年 12 月 31 日之前，才能用 BRP 或 BRC； |
| ur | اگر eVisa نہیں ہے تو BRP یا BRC صرف اسی صورت میں استعمال ہو سکتا ہے جب آپ کا ٹیسٹ کارڈ کی میعاد ختم ہونے کے 24 ماہ کے اندر اور 31 دسمبر 2026 سے پہلے ہو؛ |
| hi | अगर eVisa नहीं है तो BRP या BRC केवल तभी इस्तेमाल हो सकता है जब आपका टेस्ट कार्ड की समाप्ति के 24 महीने के भीतर और 31 दिसंबर 2026 से पहले हो; |

Evidence statement `lituk-id`: the same change.

## Statement status

| Passage | Incorrect now | Incomplete now | Outdated after 31 Dec 2026 |
|---|---|---|---|
| partner-visa-application-process, section 3 | No | No | Yes: the BRP option ends |
| settlement-after-ilr, section 2 | No | Yes: permitted uses and travel not named | Yes |
| settlement-documents-evidence, item 2 and mistakes list | No (matches the cited route page) | Yes: general limit not stated | Yes: "an expired BRP is fine" becomes misleading |
| settlement-english-life-in-uk-test, section 5 | No | Minor: BRC not mentioned; the rule is about the test date | Yes |

## Review and release procedure

1. **Owner decision.** Correct before 31 December 2026, which the proposed wording allows, or after it with dates re-read.
2. **Review.** A regulated immigration adviser (OISC/IAA) checks the wording, including the long-residence question. Fluent human-language review of zh-CN, zh-TW, ur and hi is recommended and must not be claimed until done.
3. **Re-verify.** On the day: re-read the GOV.UK pages above, because the limit has changed twice before. Re-capture the current revision IDs, content hashes and **publication IDs**. Publication IDs are not exposed by the public API; take them from the read-only production audit in the unified publisher's preflight.
4. **Backend.** Prepare four corrected Guides × five locales as a correction release with the current revisions as predecessor pins (hashes above). Run the protected unified publication workflow with owner approval, then verify the 20 API variants.
5. **Frontend.** Rebuild and run the protected deployment with separate approval, as in `docs/release/guide-content-publication.md` (frontend). The published-content check covers titles, metadata, JSON-LD, article text and sitemap dates.
6. **Live verification.** Check the four Guides in five locales: rendered and without JavaScript.

Locked content is not changed by this proposal. No revision, stage or publication has been created.
