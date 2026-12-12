import subprocess
import unittest
import zipfile
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_DIR = ROOT / "wordpress-conversion" / "brightclean-backend-console"
MAIN = PLUGIN_DIR / "brightclean-backend-console.php"
FEATURE = PLUGIN_DIR / "includes" / "class-brightclean-local-seo-geo.php"
ENGINE = PLUGIN_DIR / "assets" / "js" / "local-seo-geo-engine.js"
UI = PLUGIN_DIR / "assets" / "js" / "local-seo-geo.js"
CSS = PLUGIN_DIR / "assets" / "css" / "local-seo-geo.css"
ZIP = ROOT / "wordpress-conversion" / "dist" / "brightclean-backend-console.zip"

class LocalSeoGeoWordPressTests(unittest.TestCase):
    def test_principal_admin_page_and_legacy_finance_are_preserved(self):
        main = MAIN.read_text(encoding="utf-8")
        feature = FEATURE.read_text(encoding="utf-8")
        self.assertIn("brightclean-local-seo-geo", feature)
        self.assertIn("Local SEO & GEO", feature)
        self.assertIn("manage_options", feature)
        self.assertIn("brightclean-finance-agent", main)
        self.assertIn("brightclean_finance_agent_page", main)
        self.assertIn("Legacy Finance Agent", main)

    def test_assets_are_page_scoped_and_evidence_is_bounded(self):
        source = FEATURE.read_text(encoding="utf-8")
        self.assertIn("admin_enqueue_scripts", source)
        self.assertIn("toplevel_page_brightclean-local-seo-geo", source)
        self.assertIn("local-seo-geo-engine.js", source)
        self.assertIn("local-seo-geo.js", source)
        self.assertIn("local-seo-geo.css", source)
        self.assertIn("get_current_user_id", source)
        self.assertIn("wp_json_encode", source)
        self.assertIn("demo_unverified", source)

    def test_workspace_has_all_eight_slices_and_safety_copy(self):
        source = html.unescape(FEATURE.read_text(encoding="utf-8"))
        for marker in range(1, 9):
            self.assertIn(f'data-slice="{marker}"', source)
        for text in ("Business Identity Audit", "Local Keyword & Intent Map", "Service & Location Coverage",
                     "GEO Answer Readiness", "FAQ Builder", "GBP Assistant", "Citation & JSON-LD Checker",
                     "AI-search Simulator & Readiness Scorecard"):
            self.assertIn(text, source)
        self.assertIn("preview only", source.lower())
        self.assertIn("not a ranking prediction", source.lower())
        self.assertIn("fictional classroom", source.lower())

    def test_browser_code_has_no_network_or_unsafe_html(self):
        combined = ENGINE.read_text(encoding="utf-8") + UI.read_text(encoding="utf-8")
        for forbidden in ("fetch(", "XMLHttpRequest", ".innerHTML", "insertAdjacentHTML", "document.write"):
            self.assertNotIn(forbidden, combined)
        self.assertIn("textContent", UI.read_text(encoding="utf-8"))
        self.assertIn("localStorage", UI.read_text(encoding="utf-8"))
        self.assertIn("invalidate", UI.read_text(encoding="utf-8"))

    def test_checkbox_keeps_native_size(self):
        css = CSS.read_text(encoding="utf-8")
        self.assertIn('.bc-lsg input[type="checkbox"]{width:auto}', css)

    def test_engine_node_contract(self):
        result = subprocess.run(["node", str(ROOT / "tests" / "js" / "local-seo-geo-engine.test.js")], cwd=ROOT,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("local-seo-geo engine: PASS", result.stdout)

    def test_package_contains_feature_assets(self):
        self.assertTrue(ZIP.exists())
        with zipfile.ZipFile(ZIP) as archive:
            names = archive.namelist()
            for relative in ("includes/class-brightclean-local-seo-geo.php", "assets/js/local-seo-geo-engine.js",
                             "assets/js/local-seo-geo.js", "assets/css/local-seo-geo.css"):
                self.assertIn("brightclean-backend-console/" + relative, names)

if __name__ == "__main__": unittest.main()
