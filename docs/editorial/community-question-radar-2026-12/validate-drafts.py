"""Check the Question Radar drafts: five-locale parity, hashes, sources, links, numbers and worked examples."""

from collections import Counter
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[2] / "deploy" / "publish"))
import manifest as publishing
from promote import canonical_form

LOCALES = ("zh-CN", "zh-TW", "en", "ur", "hi")
DRAFTS = {
    "uk-private-parking-charge-notice": "household-services",
    "county-court-claim-ccj-england-wales": "money",
    "uk-faulty-goods-missing-delivery-refund": "household-services",
    "uk-energy-bill-errors-complaints": "household-services",
    "uk-hmrc-p800-simple-assessment": "money",
}
# Live Guides the drafts link to (production catalogue, 1 December 2026).
LIVE = {"household-services/uk-car-insurance-cover-before-driving", "household-services/uk-broadband-contracts-switching",
        "household-services/uk-energy-tariffs-switching", "renting/renting-energy", "money/uk-credit-history-and-credit-score",
        "money/uk-self-assessment-register-file-pay", "money/uk-paye-tax-codes-national-insurance"}
HOSTS = {"www.gov.uk", "www.citizensadvice.org.uk", "www.legislation.gov.uk", "www.justice.gov.uk", "www.ofgem.gov.uk",
         "www.financial-ombudsman.org.uk", "www.businesscompanion.info", "www.scotcourts.gov.uk", "www.nidirect.gov.uk",
         "www.stepchange.org", "www.energyombudsman.org", "www.uregni.gov.uk", "www.moneyclaims.service.gov.uk", "www.paypal.com", "www.popla.co.uk", "theias.org"}
UPDATED = {"en": "Last updated", "zh-CN": "最后更新", "zh-TW": "最後更新", "ur": "آخری تازہ کاری", "hi": "अंतिम अपडेट"}


def draft(slug, locale):
    return publishing.read_json((ROOT / "drafts" / slug / (locale + ".json")).read_bytes())


def prose(guide):
    return re.sub(r"\]\([^)]+\)", "]", guide["content"])


class DraftTest(unittest.TestCase):
    def each(self):
        for slug in DRAFTS:
            for locale in LOCALES:
                yield slug, locale, draft(slug, locale)

    def test_manifests_hashes_and_identity(self):
        self.assertEqual({p.name for p in (ROOT / "drafts").iterdir()}, set(DRAFTS))
        for slug, category in DRAFTS.items():
            group = ROOT / "drafts" / slug
            data = publishing.read_json((group / publishing.MANIFEST).read_bytes())
            self.assertTrue(publishing.valid_slug(slug) and category in publishing.DOMAINS)
            self.assertEqual((data["slug"], data["category"], data["status"]), (slug, category, "DRAFT"))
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
            for pattern in (r"^## ", r"^\d+\. ", r"^- "):
                self.assertEqual(len(re.findall(pattern, guide["content"], re.M)), len(re.findall(pattern, base["content"], re.M)), pattern)

    def test_internal_links_are_local_and_resolvable(self):
        own = {f"{c}/{s}" for s, c in DRAFTS.items()}
        for slug, locale, guide in self.each():
            links = re.findall(r"\]\((/[^)]+)\)", guide["content"])
            self.assertTrue(links)
            for link in links:
                head, rest = link[1:].split("/", 1)
                self.assertEqual(head, locale)
                self.assertIn(rest, LIVE | own)
            base = re.findall(r"\]\(/[^/]+/([^)]+)\)", draft(slug, "en")["content"])
            self.assertEqual(sorted(l[1:].split("/", 1)[1] for l in links), sorted(base))

    def test_numbers_match_across_locales(self):
        for slug, locale, guide in self.each():
            money = lambda g: Counter(re.findall(r"£[\d,]*\d", prose(g)))
            self.assertEqual(money(guide), money(draft(slug, "en")))
            forms = lambda g: Counter(re.findall(r"(?<![A-Za-z0-9])(?:N9A|N9B|N244|N245|N443|P800|P60|P45|MPAN|MPRN|POPLA|IAS|MC|JE|PayPal|Section 75)(?![A-Za-z0-9])", prose(g)))
            self.assertEqual(set(forms(guide)), set(forms(draft(slug, "en"))))

    def test_language_and_presentation(self):
        for slug, locale, guide in self.each():
            text = guide["title"] + guide["summary"] + guide["content"] + "".join(e["statement"] for e in guide["evidence"])
            self.assertEqual(guide["content"].splitlines()[0], "# " + guide["title"])
            self.assertTrue(guide["content"].splitlines()[2].startswith(UPDATED[locale] + (": " if locale in ("en", "ur", "hi") else "：") + "2026-12-01"))
            self.assertNotRegex(text, r"@|TODO|\[EDITORIAL|\[EVIDENCE:|待核对|[‪-‮�]")
            self.assertNotRegex(guide["content"], r"(?m)^\s*\|")  # the frontend renderer has no tables
            self.assertLessEqual(len(guide["title"]), 110)
            self.assertLessEqual(len(guide["summary"]), 200)
            if locale in ("hi", "ur", "en"):
                self.assertNotRegex(text, r"[㐀-鿿]")
            if locale == "ur":
                self.assertRegex(text, r"[؀-ۿ]")
                self.assertNotRegex(text, r"[ऀ-ॿ]")
                self.assertNotRegex(text, r"[يك]")  # Arabic yeh/kaf instead of Urdu letters
            if locale == "hi":
                self.assertNotRegex(text, r"[؀-ۿ]")
            if locale == "zh-CN":
                self.assertNotRegex(text, r"[裡務標準備們購買單據錶質廠繳稅額麼]")
            if locale == "zh-TW":
                self.assertNotRegex(text, r"[这们务标单据质厂缴税额么买发为从时]")

    def test_worked_examples(self):
        first = date(2026, 12, 2)
        self.assertEqual(first + timedelta(13), date(2026, 12, 15))
        self.assertGreater(date(2026, 12, 18), date(2026, 12, 15))
        self.assertEqual((date(2027, 3, 3) + timedelta(14), date(2027, 3, 3) + timedelta(28)), (date(2027, 3, 17), date(2027, 3, 31)))
        self.assertLess(date(2026, 5, 20), date(2026, 5, 2) + timedelta(30))
        self.assertEqual((90 + 30, 300 // 30, 600 // 12), (120, 10, 50))
        self.assertEqual(date(2026, 12, 1).replace(year=2025), date(2025, 12, 1))
        self.assertEqual((2026 * 12 + 11 - 1 + 3) // 12, 2027)  # 20 November 2026 plus 3 months


if __name__ == "__main__":
    unittest.main()
