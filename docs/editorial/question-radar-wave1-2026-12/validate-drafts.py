"""Check the Question Radar Wave 1 drafts: hashes, locale parity, sources, links, numbers and review boundaries.

Wave 1 drafts carry the zh-CN source and en only. zh-TW, ur and hi are held until the specialist factual review.
"""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[2] / "deploy" / "publish"))
import manifest as publishing
from promote import canonical_form

LOCALES = ("zh-CN", "en")
DRAFTS = {
    "settlement-registering-child-british-citizen": {
        "category": "settlement",
        # Live Guides linked (production catalogue, 15 December 2026).
        "live": {"settlement/settlement-children-dependants", "settlement/settlement-after-ilr", "settlement/settlement-british-citizenship",
                 "work-visa/skilled-worker-dependants", "family-visa/partner-visa-dependent-children"},
        "disclaimer": {"en": "has not been reviewed by a lawyer or by an adviser registered with the IAA",
                       "zh-CN": "没有经过律师或在 IAA 注册的顾问审核"},
        "patterns": (r"(?<![\d(])[1-4]\([1-7]A?\)", r"\b(?:MN1|UKVCAS|UAN|ILR|EUSS|IAA)\b", r"\b(?:90|180|270|990)\b", r"\b20(?:06|19|21|25|26)\b"),
    },
    "uk-unpaid-final-pay-holiday-pay": {
        "category": "money",
        "live": {"money/uk-paye-tax-codes-national-insurance", "money/national-insurance-number-newcomers",
                 "work-visa/skilled-worker-job-loss-sponsorship-ends"},
        "disclaimer": {"en": "has not been reviewed by an employment lawyer or adviser",
                       "zh-CN": "没有经过雇佣法律师或专业顾问审核"},
        "patterns": (r"\b(?:Acas|P45|PAYE|HMRC|IAA)\b", r"\b(?:5\.6|52|12|28|10)\b(?! 月)", r"\b20(?:24|26|27)\b", r"\d+%"),
    },
    "settlement-evisa-ukvi-account-problems": {
        "category": "settlement",
        "live": {"settlement/settlement-after-ilr", "renting/renting-referencing-checks"},
        "disclaimer": {"en": "has not been reviewed by an immigration adviser registered with the IAA",
                       "zh-CN": "没有经过在 IAA 注册的移民顾问审核"},
        "patterns": (r"\b(?:UKVI|GWF|UAN|ETA|EUSS|IAA|ILR)\b", r"(?<!section )(?<!## )\b(?:24|90|5|15|18)\b(?! 月)", r"\+44 \(0\)\d{3} \d{3} \d{4}"),
    },
}
HOSTS = {"www.gov.uk", "www.legislation.gov.uk", "www.acas.org.uk"}
UPDATED = {"en": "Last updated: ", "zh-CN": "最后更新："}


def draft(slug, locale):
    return publishing.read_json((ROOT / "drafts" / slug / (locale + ".json")).read_bytes())


def prose(guide):
    # Drop internal links whole (live Guide titles differ by locale), then link targets.
    return re.sub(r"\]\([^)]+\)", "]", re.sub(r"\[[^\]]*\]\(/[^)]+\)", "", guide["content"]))


class DraftTest(unittest.TestCase):
    def each(self):
        for slug in DRAFTS:
            for locale in LOCALES:
                yield slug, locale, draft(slug, locale)

    def test_manifests_hashes_and_identity(self):
        self.assertEqual({p.name for p in (ROOT / "drafts").iterdir()}, set(DRAFTS))
        for slug, cfg in DRAFTS.items():
            category = cfg["category"]
            group = ROOT / "drafts" / slug
            self.assertEqual({p.name for p in group.iterdir()}, {publishing.MANIFEST} | {l + ".json" for l in LOCALES})
            data = publishing.read_json((group / publishing.MANIFEST).read_bytes())
            self.assertTrue(publishing.valid_slug(slug) and category in publishing.DOMAINS)
            self.assertEqual((data["slug"], data["category"], data["status"], data["sourceLocale"]), (slug, category, "DRAFT", "zh-CN"))
            self.assertIn("not obtained", data["editorialStatus"])
            self.assertEqual(sorted(r["locale"] for r in data["variants"]), sorted(LOCALES))
            for row in data["variants"]:
                raw = (group / row["path"]).read_bytes()
                guide = publishing.read_json(raw)
                self.assertEqual(row["sha256"], sha256(raw).hexdigest())
                self.assertEqual(row["contentSha256"], sha256(canonical_form(guide).encode()).hexdigest())
                self.assertEqual((guide["slug"], guide["category"], guide["status"], guide["publishedAt"]), (slug, category, "DRAFT", None))

    def test_evidence_sources_and_structure_match_across_locales(self):
        for slug, locale, guide in self.each():
            base = draft(slug, "zh-CN")
            self.assertEqual(guide["sources"], base["sources"])
            shape = lambda g: [(e["key"], [(s["sourceKey"], s["locator"]) for s in e["supports"]]) for e in g["evidence"]]
            self.assertEqual(shape(guide), shape(base))
            used = re.findall(r"\(#guide-evidence-([a-z0-9-]+)\)", guide["content"])
            self.assertEqual(set(used), {e["key"] for e in guide["evidence"]})
            self.assertEqual(Counter(used), Counter(re.findall(r"\(#guide-evidence-([a-z0-9-]+)\)", base["content"])))
            self.assertEqual({s["sourceKey"] for e in guide["evidence"] for s in e["supports"]}, {s["key"] for s in guide["sources"]})
            for source in guide["sources"]:
                self.assertTrue(source["url"].startswith("https://"))
                self.assertIn(source["url"].split("/")[2], HOSTS)
            for pattern in (r"^## ", r"^\d+\. ", r"^- ", r"^> "):
                self.assertEqual(len(re.findall(pattern, guide["content"], re.M)), len(re.findall(pattern, base["content"], re.M)), pattern)

    def test_internal_links_are_local_and_resolvable(self):
        for slug, locale, guide in self.each():
            links = re.findall(r"\]\((/[^)]+)\)", guide["content"])
            self.assertTrue(links)
            for link in links:
                head, rest = link[1:].split("/", 1)
                self.assertEqual(head, locale)
            self.assertEqual({l.split("/", 2)[2] for l in links}, DRAFTS[slug]["live"])
            self.assertEqual(Counter(l.split("/", 2)[2] for l in links),
                             Counter(l.split("/", 2)[2] for l in re.findall(r"\]\((/[^)]+)\)", draft(slug, "en")["content"])))

    def test_numbers_sections_and_forms_match_across_locales(self):
        for slug, locale, guide in self.each():
            en = draft(slug, "en")
            for pattern in (r"£[\d,]*\d",) + DRAFTS[slug]["patterns"]:
                self.assertEqual(Counter(re.findall(pattern, prose(guide))), Counter(re.findall(pattern, prose(en))), (slug, locale, pattern))

    def test_review_boundaries(self):
        for slug, locale, guide in self.each():
            self.assertIn(DRAFTS[slug]["disclaimer"][locale], guide["content"])
            # No claim that a specialist, lawyer or native speaker has reviewed the draft.
            self.assertNotRegex(guide["content"], r"(?i)\b(?<!not been )reviewed by |经过.{0,6}审核(?!。)|已审核|已经审核")
            self.assertIn("IAA", guide["content"])

    def test_language_and_presentation(self):
        for slug, locale, guide in self.each():
            text = guide["title"] + guide["summary"] + guide["content"] + "".join(e["statement"] for e in guide["evidence"])
            lines = guide["content"].splitlines()
            self.assertEqual(lines[0], "# " + guide["title"])
            self.assertEqual(lines[2], UPDATED[locale] + "2026-12-15")
            self.assertNotRegex(text, r"@|TODO|\[EDITORIAL|\[EVIDENCE:|待核对|[‪-‮�]")
            self.assertNotRegex(guide["content"], r"(?m)^\s*\|")  # the frontend renderer has no tables
            self.assertLessEqual(len(guide["title"]), 140)
            self.assertLessEqual(len(guide["summary"]), 200)
            if locale == "en":
                self.assertNotRegex(text, r"[㐀-鿿]")
            if locale == "zh-CN":
                self.assertNotRegex(text, r"[裡務標準備們購買單據錶質廠繳稅額麼國將證書簽續處親屬護]")

    def test_worked_examples(self):
        from datetime import date
        # W1-A: born 2019, mother ILR 2025: still a minor at the grant; must apply before the 18th birthday in 2037.
        self.assertLess(2025, 2019 + 18)
        self.assertEqual(2019 + 18, 2037)
        self.assertEqual(11 * 90, 990)  # s1(7) normal waiver ceiling
        self.assertEqual(18 - 3, 15)  # s3(5): return by 15 to complete 3 years before 18
        # W1-B: 28 days x half the leave year - 10 taken = 4 days owed (WTR reg 14(3)(b)).
        self.assertEqual(28 * 0.5 - 10, 4)
        # W1-B: final pay due 27 Nov 2026; 6 months minus 1 day ends 26 May 2027 (Acas method, cf. 1 Oct 2026 -> 31 Mar 2027).
        self.assertEqual(date(2027, 5, 27).toordinal() - 1, date(2027, 5, 26).toordinal())
        self.assertEqual((date(2026, 11, 27).month + 6 - 1) % 12 + 1, 5)
        # W1-B: retail cap 10% of £250 = £25 (GOV.UK example basis; not quoted in the Guide).
        self.assertEqual(250 * 10 // 100, 25)


if __name__ == "__main__":
    unittest.main()
