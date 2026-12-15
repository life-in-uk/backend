# Pet insurance: five-locale replacement candidate (15 December 2026)

## Status and authorship

- **Owner decision (15 Dec 2026): ACCEPT SOURCE.** zh-CN Guide `238463ce57202126c4e687376422a67bb0893de8e19230cec052d00aa8211283` and comparison worksheet `f54d881826a695c445e26805dcfeb44c59576e480dcfb0a869a1223af9cda5ae`, both accepted without changes.
- **Source authorship.** The zh-CN source and the worksheet were prepared by the Codex Track B thread.
- **Translation authorship.** Claude (AI) translated zh-TW, en, ur and hi.
- **Reviewer eligibility.** Claude cannot review its own translations. Astra is eligible to review them, but Astra's thread wrote the source, so record that limitation in the review.
- **Review limitations.** No fluent-human or professional review is claimed. There have been 0 human reader tests.
- **No publication.** Publication needs the owner's merge and the protected *Publish reviewed guides* workflow. This is a same-URL replacement, so no frontend deployment is needed.

## How the four translations were made

- **zh-CN** `content` is byte-identical to the accepted source. Title, summary, sources and evidence are unchanged from the live Guide.
- **Reused text.** The accepted source changes only the middle of the Guide: it replaces the live section "对比限额、自付和年龄条件" with two new sections, "两张假设账单" (the worked examples) and "用这张表比较两份保单" (the comparison table). Every other line in zh-TW, en, ur and hi is **reused verbatim from the published translation**. The script check is listed below.
- **Unchanged metadata.** Title, summary, sources (including access dates) and the 4 evidence entries are byte-identical to the live Guide in every locale. Existing evidence mappings are preserved, including the `limits` statement, which still reads as the old heading.

| Locale | Lines outside new block from live | Title, summary, sources, evidence unchanged |
|---|---|---|
| zh-TW | yes | yes |
| en | yes | yes |
| ur | yes | yes |
| hi | yes | yes |

## What to review: the new block only

Check both worked examples: the same amounts, the same order (remove uncovered items → fixed excess → percentage co-payment on the remainder → cap at the remaining limit), and both results.
- Dog: reimbursement £720, your final cost £340.
- Cat: £1,912.50 before the cap, reimbursement £1,200, your final cost £1,250.

Also check that each locale keeps:
- the hypothetical-versus-actual-terms caveat;
- the distinction between paying upfront and final personal cost;
- the six comparison rows;
- the same evidence links (`limits` + `claims` after the examples, `limits` after the table).

Unconfirmed-term marker per locale:
- zh-CN: 尚未确认
- zh-TW: 尚未確認
- en: "Not yet confirmed"
- ur: "ابھی تصدیق نہیں ہوئی"
- hi: "अभी पुष्टि नहीं हुई"

No calculator, frontend change or new infrastructure is included.

### zh-TW

```markdown
## 兩張假設帳單：保險能賠多少？

金額、保障和計算順序都是**示範假設**，不代表報價或真實保單。兩例先剔除不保項目，再扣固定自負額（excess），再按剩餘可賠金額算比例共付（co-payment），最後按**剩餘理賠限額**封頂。實際保單可能用不同順序和限額算法。

| 帳單 → 本次理賠 | 狗受傷就診 | 貓的已受保病症再次就診 |
| --- | --- | --- |
| 總帳單 | £1,060 | £2,450 |
| 剔除不保項目 | 剔除 £60 不保的護理用品，剩 £1,000 | 剔除 £200 另一項明確除外的既往病症治療費，剩 £2,250 |
| 扣固定額，再扣比例 | £1,000 − £100 − £180（£900 的 20%）＝ £720 | £2,250 − £125 − £212.50（£2,125 的 10%）＝ £1,912.50 |
| 核對剩餘理賠限額 | 剩 £1,500，**賠 £720** | 之前已用掉部分額度，只剩 £1,200，**賠 £1,200** |
| 你最終自付 | **£340** | **£1,250** |

這裡算的是**最終**自付。如果沒有安排核准的理賠款直接付給獸醫，你可能要先付帳單全額，再申請理賠。[查看依據](#guide-evidence-limits) [查看依據](#guide-evidence-claims)

## 用這張表比較兩份保單

把條款頁碼或客服書面回覆記在相應格子裡。沒確認的先寫「尚未確認」。

| 要核對 | 保單 A | 保單 B |
| --- | --- | --- |
| 保費、續保條件與生效日 |  |  |
| 年度、每病或累計限額，多久重設，已用多少 |  |  |
| 固定自負額多少，按病、理賠還是年度收 |  |  |
| 比例共付多少、何時開始、和固定額及限額的扣算順序 |  |  |
| 既往病症、等待期、牙科或其他不保項目 |  |  |
| 是否要預先授權，能否直接付給獸醫 |  |  |

問清同一病因、兩側發病或復發是否合併計算。寵物年紀大了，保費和自負額可能上漲，新投保也可能有年齡限制。[查看依據](#guide-evidence-limits)
```

### en

```markdown
## Two hypothetical bills: how much would insurance pay?

The amounts, cover and calculation order are **illustrative assumptions**, not a quote or a real policy. Both examples first remove items that are not covered, then take off the fixed excess, then apply the percentage co-payment to the remaining claimable amount, and finally cap the payment at the **remaining benefit limit**. A real policy may use a different order and limit basis.

| Bill → this payment | Dog injury visit | Cat's covered condition, repeat visit |
| --- | --- | --- |
| Total bill | £1,060 | £2,450 |
| Remove items not covered | Remove £60 of uncovered care products, leaving £1,000 | Remove £200 of treatment for a separate, expressly excluded pre-existing condition, leaving £2,250 |
| Take off the excess, then the co-payment | £1,000 − £100 − £180 (20% of £900) = £720 | £2,250 − £125 − £212.50 (10% of £2,125) = £1,912.50 |
| Check the remaining benefit limit | £1,500 left, **pays £720** | Part of the limit was already used and only £1,200 is left, **pays £1,200** |
| What you pay in the end | **£340** | **£1,250** |

These figures are what you pay **in the end**. Unless the approved payment is arranged to go straight to the vet, you may have to pay the whole bill first and then claim. [Check the sources](#guide-evidence-limits) [Check the sources](#guide-evidence-claims)

## Compare two policies with this table

Write the page number in the policy wording, or the insurer's written reply, in the matching box. Until a term is confirmed, write "Not yet confirmed".

| What to check | Policy A | Policy B |
| --- | --- | --- |
| Premium, renewal conditions and start date |  |  |
| Annual, per-condition or cumulative limits, how often they reset, and how much has already been used |  |  |
| Fixed excess amount, and whether it applies per condition, per claim or per year |  |  |
| Co-payment percentage, when it starts, and the order with the excess and limits |  |  |
| Pre-existing conditions, waiting periods, dental or other exclusions |  |  |
| Whether pre-authorisation is needed and whether the insurer can pay the vet directly |  |  |

Ask whether the same cause, problems on both sides or a recurrence are treated as one condition. As a pet gets older, premiums and excesses can rise, and new policies may have age limits. [Check the sources](#guide-evidence-limits)
```

### ur

```markdown
## دو فرضی بل: انشورنس کتنا ادا کرے گی؟

رقمیں، کوریج اور حساب کی ترتیب صرف **مثال کے لیے فرض کی گئی ہیں**، یہ کوٹ یا اصل پالیسی نہیں۔ دونوں مثالوں میں پہلے وہ اشیاء نکالی جاتی ہیں جو کور نہیں، پھر طے شدہ رقم (excess) کاٹی جاتی ہے، پھر باقی قابلِ دعویٰ رقم پر فیصدی مشترکہ ادائیگی (co-payment) لگتی ہے، اور آخر میں ادائیگی **باقی ماندہ حد** تک محدود ہوتی ہے۔ اصل پالیسی کی ترتیب اور حد کا طریقہ مختلف ہو سکتا ہے۔

| بل ← اس بار کی ادائیگی | کتے کی چوٹ کا معائنہ | بلی کی کور شدہ بیماری کا دوبارہ معائنہ |
| --- | --- | --- |
| کل بل | £1,060 | £2,450 |
| غیر کور اشیاء نکالیں | £60 کی غیر کور دیکھ بھال کی اشیاء نکالیں، باقی £1,000 | ایک الگ، واضح طور پر خارج پرانی بیماری کے علاج کے £200 نکالیں، باقی £2,250 |
| پہلے excess، پھر co-payment | £1,000 − £100 − £180 (£900 کا 20%) = £720 | £2,250 − £125 − £212.50 (£2,125 کا 10%) = £1,912.50 |
| باقی ماندہ حد دیکھیں | £1,500 باقی، **ادائیگی £720** | حد کا کچھ حصہ پہلے استعمال ہو چکا، صرف £1,200 باقی، **ادائیگی £1,200** |
| آخر میں آپ کا خرچ | **£340** | **£1,250** |

یہ **آخر میں** آپ کا خرچ ہے۔ اگر منظور شدہ رقم براہِ راست ویٹ کو دینے کا انتظام نہ ہو تو آپ کو پہلے پورا بل ادا کر کے پھر دعویٰ کرنا پڑ سکتا ہے۔ [ماخذ دیکھیں](#guide-evidence-limits) [ماخذ دیکھیں](#guide-evidence-claims)

## اس جدول سے دو پالیسیوں کا موازنہ کریں

پالیسی کی شرائط کا صفحہ نمبر یا بیمہ کنندہ کا تحریری جواب متعلقہ خانے میں لکھیں۔ جو بات تصدیق نہ ہوئی ہو، وہاں "ابھی تصدیق نہیں ہوئی" لکھیں۔

| کیا دیکھنا ہے | پالیسی A | پالیسی B |
| --- | --- | --- |
| پریمیم، تجدید کی شرائط اور آغاز کی تاریخ |  |  |
| سالانہ، فی بیماری یا مجموعی حد، کتنی بار دوبارہ شروع ہوتی ہے، کتنی استعمال ہو چکی |  |  |
| طے شدہ excess کتنی، فی بیماری، فی دعویٰ یا فی سال |  |  |
| co-payment کتنا، کب شروع، اور excess اور حد کے ساتھ کٹوتی کی ترتیب |  |  |
| پرانی بیماری، انتظار کی مدت، دانت یا دیگر اخراج |  |  |
| پیشگی اجازت درکار ہے یا نہیں، کیا ویٹ کو براہِ راست ادائیگی ہو سکتی ہے |  |  |

پوچھیں کہ ایک ہی وجہ، دونوں طرف کی بیماری یا دوبارہ ہونے والی بیماری کو ایک شمار کیا جاتا ہے یا نہیں۔ عمر بڑھنے پر پریمیم اور excess بڑھ سکتے ہیں، اور نئی پالیسی کے لیے عمر کی حد ہو سکتی ہے۔ [ماخذ دیکھیں](#guide-evidence-limits)
```

### hi

```markdown
## दो काल्पनिक बिल: बीमा कितना देगा?

रकम, कवर और गणना का क्रम केवल **उदाहरण के लिए माने गए** हैं, ये कोटेशन या असली पॉलिसी नहीं हैं। दोनों उदाहरणों में पहले वे चीज़ें हटाई जाती हैं जो कवर नहीं हैं, फिर तय हिस्सा (excess) घटाया जाता है, फिर बची दावा-योग्य रकम पर प्रतिशत वाला साझा भुगतान (co-payment) लगता है, और आख़िर में भुगतान **बची हुई सीमा** तक सीमित होता है। असली पॉलिसी में क्रम और सीमा का तरीका अलग हो सकता है।

| बिल → इस बार का भुगतान | कुत्ते की चोट की जाँच | बिल्ली की कवर बीमारी की दोबारा जाँच |
| --- | --- | --- |
| कुल बिल | £1,060 | £2,450 |
| कवर न होने वाली चीज़ें हटाएँ | £60 की बिना कवर देखभाल सामग्री हटाएँ, बचे £1,000 | एक अलग, स्पष्ट रूप से बाहर रखी पहले से मौजूद बीमारी के इलाज के £200 हटाएँ, बचे £2,250 |
| पहले excess, फिर co-payment | £1,000 − £100 − £180 (£900 का 20%) = £720 | £2,250 − £125 − £212.50 (£2,125 का 10%) = £1,912.50 |
| बची हुई सीमा देखें | £1,500 बचे, **भुगतान £720** | सीमा का कुछ हिस्सा पहले इस्तेमाल हो चुका, सिर्फ़ £1,200 बचे, **भुगतान £1,200** |
| आख़िर में आपका खर्च | **£340** | **£1,250** |

यह **आख़िर में** आपका खर्च है। अगर मंज़ूर रकम सीधे पशु-चिकित्सक को देने की व्यवस्था नहीं है, तो आपको पहले पूरा बिल भरकर फिर दावा करना पड़ सकता है। [स्रोत देखें](#guide-evidence-limits) [स्रोत देखें](#guide-evidence-claims)

## इस तालिका से दो पॉलिसियों की तुलना करें

पॉलिसी की शर्तों का पेज नंबर या बीमाकर्ता का लिखित जवाब सही खाने में लिखें। जो बात पक्की न हुई हो, वहाँ "अभी पुष्टि नहीं हुई" लिखें।

| क्या जाँचना है | पॉलिसी A | पॉलिसी B |
| --- | --- | --- |
| प्रीमियम, नवीनीकरण की शर्तें और शुरू होने की तारीख |  |  |
| सालाना, प्रति बीमारी या कुल सीमा, कितनी बार फिर शुरू होती है, कितनी इस्तेमाल हुई |  |  |
| तय excess कितना, प्रति बीमारी, प्रति दावा या प्रति वर्ष |  |  |
| co-payment कितना, कब शुरू, और excess व सीमा के साथ कटौती का क्रम |  |  |
| पहले से मौजूद बीमारी, प्रतीक्षा अवधि, दाँत या अन्य अपवाद |  |  |
| पहले से अनुमति चाहिए या नहीं, क्या पशु-चिकित्सक को सीधा भुगतान हो सकता है |  |  |

पूछें कि एक ही कारण, शरीर के दोनों ओर की समस्या या दोबारा होने वाली बीमारी को एक माना जाता है या नहीं। उम्र बढ़ने पर प्रीमियम और excess बढ़ सकते हैं, और नई पॉलिसी की उम्र सीमा हो सकती है। [स्रोत देखें](#guide-evidence-limits)
```

## Checks (15 Dec 2026)

- `release_manifest.py --check-releases`: all 5 specs verified, including `pet-insurance-replacement.json`. Its generated zips were deleted.
- deploy/publish unit tests: OK.
- Java reader and quality gate (temporary test, not committed): 5/5 accepted, 0 blocking. Each locale has one warning, `LAST_UPDATED_MISSING`. The live predecessor has no labelled date line either, and adding one would change the accepted zh-CN bytes. Owner decision if a date line is wanted.
- Amount and percentage multisets are identical across all five locales. Table rows, section count and evidence anchors are identical across all five.

## Before dispatch (existing workflow step 4)

- Re-verify the five predecessor hashes (revision `0dfb5350-9f5e-4d2d-9720-1c94d2d7eb7e`). They matched the live API on 15 Dec.
- Recheck the insurance sources in a browser. MoneyHelper, ABI and two Petplan pages return 403 to automated fetches. FOS, the Petplan PDF, the CMA report and the 2012 Act returned 200 on 15 Dec.

## Companion

`PET-COMPARISON-WORKSHEET.md` is the owner-accepted worksheet, byte-identical (`f54d8818…`). It is kept as a reference and is not part of the publisher archive. It has not been translated, because the owner asked only for the Guide variants.

## Translation review and EN-1 correction (15 Dec 2026)

- **Astra's targeted translation review of `cd0533a`:**
  - zh-TW, ur and hi: GO, preserved.
  - en: NO-GO on EN-1 only. The comparison-table row "Annual, per-condition or lifetime limits, how often they reset, how much is used" brought in a duration the Chinese 累计 does not impose, and could be confused with Lifetime cover.
- **EN-1: CORRECTED, pending Astra's targeted verification.**
  - The row now reads "Annual, per-condition or cumulative limits, how often they reset, and how much has already been used" (the owner-specified wording).
  - Changed files: the English file, the en hashes in `EDITORIAL-MANIFEST.json`, and the spec's `manifestSha256`.
  - Unchanged: every other English byte, all other locales, the zh-CN source and the worksheet.
- **Source access.** Astra's review evidence (`~/.local/state/life-in-uk/pr116-translation-review-20261215/sources.json`) records the outcome of each source on 15 Dec 2026, and is preserved unchanged.
  - Four HTML pages returned HTTP 403 challenges to direct browser requests, and the PDF browser snapshot was empty.
  - An alternative web reader returned substantive content for every exact URL. The Petplan FAQ copy was three days old.
  - **Direct-browser verification of the four HTML pages is still outstanding before dispatch. It has not passed.**
- **Publication day.** Immediately before dispatch, re-read the live revision and all five live content hashes against the pinned predecessors. Stop on any mismatch.
