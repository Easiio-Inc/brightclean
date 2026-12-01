import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "wordpress-conversion" / "brightclean-backend-console" / "brightclean-backend-console.php"
ZIP = ROOT / "wordpress-conversion" / "dist" / "brightclean-backend-console.zip"


class BackendConsolePluginTests(unittest.TestCase):
    def test_plugin_registers_admin_only_console_menu(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Plugin Name: BrightClean Backend Console", source)
        self.assertIn("add_menu_page", source)
        self.assertIn("manage_options", source)
        self.assertIn("current_user_can( 'manage_options' )", source)

    def test_plugin_embeds_configurable_loopback_console_safely(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("BRIGHTCLEAN_BACKEND_CONSOLE_URL", source)
        self.assertIn("http://127.0.0.1:8200/", source)
        self.assertIn("esc_url", source)
        self.assertIn("<iframe", source)
        self.assertIn("referrerpolicy=\"no-referrer\"", source)
        self.assertIn("sandbox=\"allow-forms allow-modals allow-same-origin allow-scripts allow-downloads\"", source)

    def test_installable_zip_contains_rooted_plugin(self):
        self.assertTrue(ZIP.exists())
        with zipfile.ZipFile(ZIP) as archive:
            self.assertEqual(archive.testzip(), None)
            self.assertIn(
                "brightclean-backend-console/brightclean-backend-console.php",
                archive.namelist(),
            )

    def test_playground_mounts_and_activates_console_plugin(self):
        start_script = (ROOT / "wordpress-conversion" / "start-local-wordpress.sh").read_text(encoding="utf-8")
        blueprint = (ROOT / "wordpress-conversion" / "blueprint.json").read_text(encoding="utf-8")
        self.assertIn("/wordpress/wp-content/plugins/brightclean-backend-console", start_script)
        self.assertIn('"step": "activatePlugin"', blueprint)
        self.assertIn('"pluginPath": "/wordpress/wp-content/plugins/brightclean-backend-console/brightclean-backend-console.php"', blueprint)


if __name__ == "__main__":
    unittest.main()
