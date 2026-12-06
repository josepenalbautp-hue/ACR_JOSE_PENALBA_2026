import sys
import tempfile
import unittest
from pathlib import Path

from openpyxl import Workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "EXCEL"))

from audit_acr_cooling_load_master import (  # noqa: E402
    REGISTER_FORMULA_COLUMNS,
    audit_workbook,
    create_working_copy,
)


class CoolingLoadMasterAuditTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.root = Path(self.temporary_directory.name)

    def _save_workbook(self, name="sample.xlsx"):
        workbook = Workbook()
        inputs = workbook.active
        inputs.title = "01_PROJECT_INPUTS"
        index = workbook.create_sheet("03_TABLE_INDEX")
        dashboard = workbook.create_sheet("17_DASHBOARD")
        pending = workbook.create_sheet("20_PENDING_DATA")
        workbook.create_sheet("13_AUTO_WALL_ROOF")
        index["A3"] = "Canonical ID"
        index["F3"] = "Status"
        dashboard["B4"] = 1
        dashboard["B5"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"READY")'
        dashboard["B6"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"PENDING")'
        dashboard["B7"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"RECONCILE")'
        dashboard["B11"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"READY")'
        dashboard["B12"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"PROVISIONAL")'
        dashboard["B13"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"PENDING")'
        dashboard["B14"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"RECONCILE")'
        for row, source in zip((4, 5, 6, 7), ("B48", "B49", "B50", "B51")):
            dashboard[f"F{row}"] = f"='01_PROJECT_INPUTS'!{source}"
        destination = self.root / name
        workbook.save(destination)
        return destination

    def test_detects_demo_values_in_primary_inputs(self):
        path = self._save_workbook()
        workbook = Workbook()
        inputs = workbook.active
        inputs.title = "01_PROJECT_INPUTS"
        inputs["B23"] = "Washington, D.C."
        inputs["B27"] = 40
        inputs["B28"] = "July"
        inputs["B29"] = 14
        inputs["F34"] = 1200
        workbook.save(path)

        result = audit_workbook(path)
        demo_cells = {
            finding["cell_or_range"]
            for finding in result["findings"]
            if finding["category"] == "DEMO_INPUT"
        }
        self.assertTrue({"B23", "B27", "B28", "B29", "F34"}.issubset(demo_cells))
        self.assertTrue(result["exists"])
        self.assertGreater(result["size_bytes"], 0)

    def test_reports_missing_master_file(self):
        result = audit_workbook(self.root / "missing.xlsx")
        self.assertFalse(result["exists"])
        self.assertEqual(result["findings"][0]["category"], "MASTER_NOT_FOUND")

    def test_requires_inputs_only_for_active_register_rows(self):
        path = self._save_workbook()
        workbook = Workbook()
        inputs = workbook.active
        inputs.title = "01_PROJECT_INPUTS"
        inputs["A34"] = 1
        inputs["C34"] = "Wall 6.2-6.4"
        inputs["E34"] = "WB03-19"
        inputs["F34"] = 100
        inputs["G34"] = 14
        inputs["H34"] = "July"
        inputs["I34"] = 40
        workbook.save(path)

        result = audit_workbook(path)
        missing = {
            finding["cell_or_range"]
            for finding in result["findings"]
            if finding["category"] in {
                "REQUIRED_INPUT_MISSING",
                "REQUIRED_GLOBAL_INPUT_MISSING",
            }
        }
        self.assertIn("D34", missing)
        self.assertIn("I22", missing)
        self.assertIn("I27", missing)
        self.assertNotIn("C35", missing)

    def test_finds_missing_formulas_in_master_register(self):
        path = self._save_workbook()
        workbook = Workbook()
        inputs = workbook.active
        inputs.title = "01_PROJECT_INPUTS"
        inputs["A34"] = 1
        inputs["L34"] = "=1+1"
        workbook.save(path)

        result = audit_workbook(path)
        coverage = result["register"]
        missing = set(coverage["missing"])
        expected = {
            f"{column}34"
            for column in REGISTER_FORMULA_COLUMNS
            if column != "L"
        }
        self.assertEqual(coverage["formula_expected"], len(REGISTER_FORMULA_COLUMNS))
        self.assertEqual(coverage["formula_present"], 1)
        self.assertEqual(missing, expected)

    def test_detects_excel_errors_external_links_and_broken_sheets(self):
        path = self._save_workbook()
        workbook = Workbook()
        sheet = workbook.active
        sheet["A1"] = "=#REF!+1"
        sheet["A2"] = "='[Other.xlsx]Sheet1'!A1"
        sheet["A3"] = "='Missing Sheet'!A1"
        sheet["A4"] = "NOT FOUND"
        workbook.save(path)

        result = audit_workbook(path)
        categories = [finding["category"] for finding in result["findings"]]
        self.assertIn("BROKEN_FORMULA_REFERENCE", categories)
        self.assertIn("EXTERNAL_WORKBOOK_LINK", categories)
        self.assertIn("BROKEN_SHEET_REFERENCE", categories)
        self.assertIn("ERROR_TEXT", categories)
        self.assertGreaterEqual(result["errors"]["external_formula_links"], 1)

    def test_flags_inconsistent_dashboard_status_formula(self):
        path = self._save_workbook()
        workbook = Workbook()
        inputs = workbook.active
        inputs.title = "01_PROJECT_INPUTS"
        index = workbook.create_sheet("03_TABLE_INDEX")
        dashboard = workbook.create_sheet("17_DASHBOARD")
        workbook.create_sheet("20_PENDING_DATA")
        index["A4"] = "roof_cltd"
        index["F4"] = "READY"
        dashboard["B4"] = 1
        dashboard["B5"] = '=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"PENDING")'
        for coordinate, status in (
            ("B6", "PENDING"), ("B7", "RECONCILE"), ("B11", "READY"),
            ("B12", "PROVISIONAL"), ("B13", "PENDING"), ("B14", "RECONCILE"),
        ):
            dashboard[coordinate] = (
                f'=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"{status}")'
            )
        for row, source in zip((4, 5, 6, 7), ("B48", "B49", "B50", "B51")):
            dashboard[f"F{row}"] = f"='01_PROJECT_INPUTS'!{source}"
        workbook.save(path)

        result = audit_workbook(path)
        self.assertIn(
            "DASHBOARD_FORMULA_MISMATCH",
            [finding["category"] for finding in result["findings"]],
        )

    def test_accepts_table_index_shortcuts_for_data_sheet_targets(self):
        path = self._save_workbook()
        workbook = Workbook()
        index = workbook.active
        index.title = "03_TABLE_INDEX"
        index["A4"] = "wall_cltd"
        index["F4"] = "PROVISIONAL"
        index["G4"] = "05/15_DB_6_2"
        dashboard = workbook.create_sheet("17_DASHBOARD")
        workbook.create_sheet("01_PROJECT_INPUTS")
        workbook.create_sheet("20_PENDING_DATA")
        workbook.create_sheet("05_DB_6_2")["A1"] = "source data"
        workbook.create_sheet("15_DB_6_2_NORMALIZED")["A1"] = "normalized data"
        for coordinate, status in (
            ("B5", "READY"), ("B6", "PENDING"), ("B7", "RECONCILE"),
            ("B11", "READY"), ("B12", "PROVISIONAL"),
            ("B13", "PENDING"), ("B14", "RECONCILE"),
        ):
            dashboard[coordinate] = (
                f'=COUNTIF(\'03_TABLE_INDEX\'!$F$4:$F$23,"{status}")'
            )
        dashboard["B4"] = 1
        for row, source in zip((4, 5, 6, 7), ("B48", "B49", "B50", "B51")):
            dashboard[f"F{row}"] = f"='01_PROJECT_INPUTS'!{source}"
        workbook.save(path)

        result = audit_workbook(path)
        self.assertNotIn(
            "TABLE_DATA_TARGET_MISSING",
            [finding["category"] for finding in result["findings"]],
        )

    def test_copy_requires_explicit_authorization_and_real_data_manifest(self):
        master = self.root / "master.xlsx"
        master.write_bytes(b"test master")
        destination = self.root / "working.xlsx"

        with self.assertRaises(PermissionError):
            create_working_copy(master, destination)
        with self.assertRaises(ValueError):
            create_working_copy(master, destination, authorized=True)
        self.assertFalse(destination.exists())

        manifest = self.root / "manifest.json"
        manifest.write_text(
            '{"authorization": true, "data_status": "verified_real", '
            '"project": "ACR", "location": {"value": "Panama", "source": "site records"}, '
            '"inputs": [{"value": "estimated", "source": "not a verified source"}]}',
            encoding="utf-8",
        )
        with self.assertRaises(ValueError):
            create_working_copy(
                master,
                destination,
                authorized=True,
                real_data_manifest=manifest,
            )
        self.assertFalse(destination.exists())


if __name__ == "__main__":
    unittest.main()
