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
        self.assertIn("wp_parse_url( home_url( '/' ), PHP_URL_HOST )", source)
        self.assertIn("':8200/'", source)
        self.assertIn("esc_url", source)
        self.assertIn("<iframe", source)
        self.assertIn("referrerpolicy=\"no-referrer\"", source)
        self.assertIn("sandbox=\"allow-forms allow-modals allow-same-origin allow-scripts allow-downloads\"", source)

    def test_plugin_registers_admin_only_finance_agent_submenu(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("add_submenu_page", source)
        self.assertIn("brightclean-finance-agent", source)
        self.assertIn("brightclean_finance_agent_page", source)
        self.assertIn("Finance Agent", source)
        self.assertGreaterEqual(source.count("manage_options"), 3)

    def test_finance_agent_dashboard_preserves_complete_workflow(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn('data-brightclean-finance-agent-dashboard', source)
        self.assertIn("Class 5 Finance Agent", source)
        self.assertIn("Receipt & Invoice Inbox", source)
        self.assertIn("Review Transactions", source)
        self.assertIn("Monthly Summary", source)
        self.assertIn("AI CFO Assistant", source)
        self.assertIn("Export Center", source)
        self.assertIn("Slice 2", source)
        self.assertIn("This is not tax, legal, or accounting advice", source)

    def test_finance_agent_slice_two_has_review_first_inbox(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 6", source)
        self.assertIn('data-finance-inbox', source)
        self.assertIn('data-finance-source-text', source)
        self.assertIn('data-finance-source-file', source)
        self.assertIn('accept="image/*,.pdf,.txt"', source)
        self.assertIn('data-finance-extract', source)
        self.assertIn('data-finance-use-sample', source)
        self.assertIn('data-finance-clear', source)
        self.assertIn("Nothing is saved until you review it", source)

    def test_finance_agent_slice_two_extracts_a_reviewable_transaction(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn('data-finance-review', source)
        self.assertIn('data-finance-review-status', source)
        self.assertIn('data-finance-field="vendor_or_customer"', source)
        self.assertIn('data-finance-field="amount"', source)
        self.assertIn('data-finance-field="date"', source)
        self.assertIn('data-finance-field="category"', source)
        self.assertIn('data-finance-field="business_purpose"', source)
        self.assertIn('data-finance-field="confidence"', source)
        self.assertIn('data-finance-field="review_needed"', source)
        self.assertIn("function brightcleanFinanceExtract", source)
        self.assertIn("function brightcleanFinanceClassify", source)
        self.assertIn("Review required", source)
        self.assertIn("Export requires a separate preview and approval", source)

    def test_finance_agent_slice_three_requires_validation_and_approval(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 6", source)
        self.assertIn('data-finance-approval', source)
        self.assertIn('data-finance-save', source)
        self.assertIn('data-finance-validation', source)
        self.assertIn("function brightcleanFinanceValidate", source)
        self.assertIn("I reviewed and corrected every required field", source)
        self.assertIn("Save reviewed transaction", source)
        self.assertIn("Approval is required before saving", source)

    def test_finance_agent_slice_three_uses_user_scoped_local_storage(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("get_current_user_id()", source)
        self.assertIn("brightcleanFinanceTransactions:v1:user-", source)
        self.assertIn("window.localStorage", source)
        self.assertIn("function brightcleanFinanceLoadRecords", source)
        self.assertIn("function brightcleanFinanceSaveRecords", source)
        self.assertIn("No bank, tax ID, card, or customer payment details", source)

    def test_finance_agent_slice_three_renders_editable_reviewed_records(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn('data-finance-records', source)
        self.assertIn('data-finance-record-count', source)
        self.assertIn("function brightcleanFinanceRenderRecords", source)
        self.assertIn("data-finance-edit", source)
        self.assertIn("data-finance-delete", source)
        self.assertIn("Edit", source)
        self.assertIn("Delete", source)
        self.assertIn("Nothing saved yet", source)
        self.assertIn("Export requires a separate preview and approval", source)

    def test_finance_agent_slice_four_renders_monthly_summary_controls(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 6", source)
        self.assertIn('data-finance-month', source)
        self.assertIn('data-finance-summary', source)
        self.assertIn('data-finance-summary-status', source)
        self.assertIn('data-finance-summary-income', source)
        self.assertIn('data-finance-summary-expenses', source)
        self.assertIn('data-finance-summary-net', source)
        self.assertIn('data-finance-summary-count', source)
        self.assertIn("Monthly Summary", source)

    def test_finance_agent_slice_four_summarizes_reviewed_records_only(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("function brightcleanFinanceBuildMonthlySummary", source)
        self.assertIn("function brightcleanFinanceRenderSummary", source)
        self.assertIn("record.review_needed===false", source)
        self.assertIn("record.date.slice(0,7)===month", source)
        self.assertIn("income-expenses", source)
        self.assertIn('data-finance-category-breakdown', source)
        self.assertIn("No reviewed transactions for this month", source)

    def test_finance_agent_slice_four_keeps_currencies_separate(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn('data-finance-summary-currency', source)
        self.assertIn("function brightcleanFinanceSummaryCurrencies", source)
        self.assertIn("Currencies are never converted or combined", source)
        self.assertIn("Summary calculations stay in this browser", source)

    def test_finance_agent_slice_five_renders_review_only_cfo_workspace(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 6", source)
        self.assertIn('data-finance-cfo', source)
        self.assertIn('data-finance-cfo-question', source)
        self.assertIn('data-finance-cfo-build', source)
        self.assertIn('data-finance-cfo-clear', source)
        self.assertIn('data-finance-cfo-status', source)
        self.assertIn('data-finance-cfo-output', source)
        self.assertIn("AI CFO Assistant", source)

    def test_finance_agent_slice_five_builds_guidance_from_selected_reviewed_summary(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("function brightcleanFinanceBuildCfoGuidance", source)
        self.assertIn("brightcleanFinanceBuildMonthlySummary(records,month,currency)", source)
        self.assertIn("record.review_needed===false", source)
        self.assertIn("Evidence used", source)
        self.assertIn("Income minus expenses", source)
        self.assertIn("No reviewed transactions match the selected month and currency", source)

    def test_finance_agent_slice_five_is_advisory_and_never_takes_financial_action(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Generate guidance draft", source)
        self.assertIn("Review before acting", source)
        self.assertIn("No financial action is taken", source)
        self.assertIn("does not approve spending", source)
        self.assertIn("does not move money", source)
        self.assertIn("This is not tax, legal, or accounting advice", source)

    def test_finance_agent_step_five_renders_review_first_export_center(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 6", source)
        self.assertIn('data-finance-export', source)
        self.assertIn('data-finance-export-preview', source)
        self.assertIn('data-finance-export-approval', source)
        self.assertIn('data-finance-export-download', source)
        self.assertIn('data-finance-export-copy', source)
        self.assertIn('data-finance-export-status', source)

    def test_finance_agent_step_five_exports_only_selected_approved_records(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("function brightcleanFinanceBuildExport", source)
        self.assertIn("record.review_needed===false", source)
        self.assertIn("record.date.slice(0,7)===month", source)
        self.assertIn("String(record.currency).toUpperCase()===currency", source)
        self.assertIn("Date,Type,Vendor/Customer,Description,Category,Amount,Currency,Business Purpose,Confidence", source)
        self.assertIn("function brightcleanFinanceCsvCell", source)

    def test_finance_agent_step_five_requires_preview_and_explicit_approval(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Preview reviewed rows", source)
        self.assertIn("I reviewed this exact export preview", source)
        self.assertIn("Export approval is required", source)
        self.assertIn("No reviewed transactions match the selected month and currency", source)
        self.assertIn("No Google Sheets, accounting system, or external service is contacted", source)
        self.assertIn("Scroll horizontally to inspect every CSV column", source)
        self.assertIn("overflow-x:auto", source)

    def test_finance_agent_slice_six_renders_demo_and_audit_center(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 6", source)
        self.assertIn("Demo & Audit Center", source)
        self.assertIn('data-finance-demo-scenario', source)
        self.assertIn('data-finance-demo-load', source)
        self.assertIn('data-finance-demo-reset', source)
        self.assertIn('data-finance-demo-print', source)
        self.assertIn('data-finance-audit-list', source)
        self.assertIn('data-finance-readiness-list', source)

    def test_finance_agent_slice_six_uses_fictional_bounded_scenarios(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("function brightcleanFinanceDemoRecords", source)
        self.assertIn("Fictional classroom data", source)
        self.assertIn("Profitable month", source)
        self.assertIn("High-expense month", source)
        self.assertIn("Mixed-currency review", source)
        self.assertIn("Needs review", source)
        self.assertIn("Excluded from summary/export", source)

    def test_finance_agent_slice_six_tracks_session_audit_and_readiness(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("function brightcleanFinanceAudit", source)
        self.assertIn("function brightcleanFinanceRenderReadiness", source)
        self.assertIn("Session-only audit trail", source)
        self.assertIn("Export explicitly approved", source)
        self.assertIn("No event is sent to a server", source)

    def test_finance_agent_slice_six_requires_confirmation_before_reset(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Clear all browser-local finance records and the session audit trail?", source)
        self.assertIn("window.confirm", source)
        self.assertIn("window.print()", source)
        self.assertIn("brightclean-danger-button", source)

    def test_finance_agent_slice_seven_renders_teacher_student_handoff(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 7", source)
        self.assertIn("Teacher & Student Handoff", source)
        self.assertIn('data-finance-handoff', source)
        self.assertIn('data-finance-handoff-role', source)
        self.assertIn('data-finance-handoff-build', source)
        self.assertIn('data-finance-handoff-output', source)

    def test_finance_agent_slice_seven_builds_evidence_grounded_packet(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("function brightcleanFinanceBuildHandoff", source)
        self.assertIn("Selected month and currency", source)
        self.assertIn("Reviewed records included", source)
        self.assertIn("Unreviewed records excluded", source)
        self.assertIn("Completion checklist", source)
        self.assertIn("Questions for teacher review", source)

    def test_finance_agent_slice_seven_requires_exact_packet_review(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("I reviewed this exact handoff packet", source)
        self.assertIn('data-finance-handoff-approval', source)
        self.assertIn('data-finance-handoff-copy', source)
        self.assertIn('data-finance-handoff-download', source)
        self.assertIn("brightcleanFinanceResetHandoff", source)
        self.assertIn("Handoff approval is required", source)

    def test_finance_agent_slice_seven_is_local_and_privacy_safe(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("No student name, email, or sensitive financial data is required", source)
        self.assertIn("No email, LMS, cloud drive, or external service is contacted", source)
        self.assertIn("After copying or downloading, you are responsible for where the packet is stored or shared", source)
        self.assertIn("text/plain", source)
        self.assertIn("handoffEvents", source)

    def test_finance_agent_slice_eight_renders_controlled_integration_preview(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Class 5 · Slice 8", source)
        self.assertIn("Controlled Integration Preview", source)
        self.assertIn('data-finance-integration', source)
        self.assertIn('data-finance-integration-source', source)
        self.assertIn('data-finance-integration-stage', source)
        self.assertIn('data-finance-integration-output', source)

    def test_finance_agent_slice_eight_supports_mapping_validation_and_duplicates(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("function brightcleanFinanceParseCsv", source)
        self.assertIn("function brightcleanFinanceBuildIntegrationPreview", source)
        self.assertIn("Source column mapping", source)
        self.assertIn("Required fields", source)
        self.assertIn("Duplicate", source)
        self.assertIn("Invalid rows are blocked", source)

    def test_finance_agent_slice_eight_is_dry_run_only(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("Dry run only", source)
        self.assertIn("No rows will be appended or imported", source)
        self.assertIn("No Google Sheets, QuickBooks, Wave, bank, or accounting API is contacted", source)
        self.assertIn("does not write to any external system", source)
        self.assertNotIn("fetch(integration", source)

    def test_finance_agent_slice_eight_requires_exact_plan_approval(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertIn("I reviewed this exact dry-run plan", source)
        self.assertIn('data-finance-integration-approval', source)
        self.assertIn('data-finance-integration-copy', source)
        self.assertIn('data-finance-integration-download', source)
        self.assertIn("brightcleanFinanceResetIntegration", source)
        self.assertIn("Integration plan approval is required", source)

    def test_finance_agent_stylesheet_is_complete(self):
        source = PLUGIN.read_text(encoding="utf-8")
        self.assertNotIn("[truncated]", source)
        self.assertIn(".brightclean-file-box{", source)
        self.assertIn(".brightclean-records-panel{", source)
        self.assertIn(".brightclean-summary-panel{", source)
        self.assertIn(".brightclean-cfo-panel{", source)
        self.assertIn(".brightclean-export-panel{", source)

    def test_installable_zip_contains_rooted_plugin(self):
        self.assertTrue(ZIP.exists())
        with zipfile.ZipFile(ZIP) as archive:
            self.assertEqual(archive.testzip(), None)
            self.assertIn(
                "brightclean-backend-console/brightclean-backend-console.php",
                archive.namelist(),
            )
            packaged_source = archive.read(
                "brightclean-backend-console/brightclean-backend-console.php"
            ).decode("utf-8")
            self.assertEqual(packaged_source, PLUGIN.read_text(encoding="utf-8"))

    def test_playground_mounts_and_activates_console_plugin(self):
        start_script = (ROOT / "wordpress-conversion" / "start-local-wordpress.sh").read_text(encoding="utf-8")
        blueprint = (ROOT / "wordpress-conversion" / "blueprint.json").read_text(encoding="utf-8")
        self.assertIn("/wordpress/wp-content/plugins/brightclean-backend-console", start_script)
        self.assertIn('"step": "activatePlugin"', blueprint)
        self.assertIn('"pluginPath": "/wordpress/wp-content/plugins/brightclean-backend-console/brightclean-backend-console.php"', blueprint)


if __name__ == "__main__":
    unittest.main()
