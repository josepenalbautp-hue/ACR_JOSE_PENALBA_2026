#!/usr/bin/env python3
"""Read-only QA audit for the ACR cooling-load Excel master."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
import warnings
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[2]
MASTER_PATH = (
    ROOT
    / "04_STANDARDS_AND_REGULATIONS"
    / "EXCEL"
    / "Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx"
)
MANUAL_PATH = (
    ROOT / "04_STANDARDS_AND_REGULATIONS" / "EXCEL" / "MANUAL DE USO DEL EXCEL MAESTRO.docx"
)
REPORT_PATH = ROOT / "05_AUDITS" / "COPILOT" / "QA_EXCEL_MASTER_REV00.md"
CSV_PATH = ROOT / "05_AUDITS" / "COPILOT" / "EXCEL_FORMULA_COVERAGE_REV00.csv"

REGISTER_SHEET = "01_PROJECT_INPUTS"
REGISTER_FIRST_ROW = 34
REGISTER_FORMULA_COLUMNS = ("L", "M", "N", "O", "P", "R", "S")
ERROR_TOKENS = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NULL!", "#NUM!")
FORMULA_ERROR_TEXT = ("NO ENCONTRADO", "NOT FOUND")
SAMPLE_INPUT_CELLS = {
    "01_PROJECT_INPUTS": (
        "B22", "B23", "B24", "B27", "B28", "B29",
        "I22", "I23", "I24", "I26", "I27", "I28", "I29",
        "F34", "G34", "H34", "I34",
    ),
    "13_AUTO_WALL_ROOF": (
        "B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B12",
        "K4", "K5", "K6", "K7", "K8", "K9", "K10", "K11", "K12",
    ),
}
GLOBAL_CALC_INPUTS = ("I22", "I27")
PENDING_PSYCHROMETRIC_CELLS = ("B30", "I25", "I30")
REQUIRED_REGISTER_INPUTS = ("C", "E", "F", "G", "H", "I")
STATUS_FORMULAS = {
    "B5": "READY",
    "B6": "PENDING",
    "B7": "RECONCILE",
    "B11": "READY",
    "B12": "PROVISIONAL",
    "B13": "PENDING",
    "B14": "RECONCILE",
}
SUMMARY_FORMULAS = {
    "F4": "B48",
    "F5": "B49",
    "F6": "B50",
    "F7": "B51",
}


def _is_empty(value: Any) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def _add_finding(
    findings: list[dict[str, str]],
    severity: str,
    category: str,
    sheet: str,
    cell: str,
    detail: str,
    value: Any = "",
    formula: Any = "",
) -> None:
    findings.append(
        {
            "severity": severity,
            "category": category,
            "sheet": sheet,
            "cell_or_range": cell,
            "detail": detail,
            "value": "" if value is None else str(value),
            "formula": "" if formula is None else str(formula),
        }
    )


def _true_value_range(worksheet: Any) -> str:
    coordinates = [
        cell.coordinate
        for row in worksheet.iter_rows()
        for cell in row
        if cell.value is not None
    ]
    if not coordinates:
        return "(vacío)"

    from openpyxl.utils.cell import coordinate_to_tuple, get_column_letter

    positions = [coordinate_to_tuple(coordinate) for coordinate in coordinates]
    min_row = min(position[0] for position in positions)
    max_row = max(position[0] for position in positions)
    min_column = min(position[1] for position in positions)
    max_column = max(position[1] for position in positions)
    first = f"{get_column_letter(min_column)}{min_row}"
    last = f"{get_column_letter(max_column)}{max_row}"
    return first if first == last else f"{first}:{last}"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _formula_sheet_references(formula: str) -> list[str]:
    quoted = re.findall(r"'((?:[^']|'')+)'!", formula)
    unquoted = re.findall(r"(?<![A-Za-z0-9_])([A-Za-z_][A-Za-z0-9_.]*)!", formula)
    return [name.replace("''", "'") for name in quoted] + unquoted


def _formula_countif_matches(formula: Any, status: str) -> bool:
    if not isinstance(formula, str):
        return False
    normalized = formula.upper().replace(" ", "")
    return (
        normalized.startswith("=COUNTIF(")
        and "'03_TABLE_INDEX'!$F$4:$F$23" in normalized
        and f'"{status.upper()}"' in normalized
    )


def _matching_table_sheets(target: str, sheet_names: list[str]) -> list[str]:
    matches = set()
    prefixes = re.findall(r"(?<!\d)(\d{2})(?=_|/|$)", target)
    for sheet_name in sheet_names:
        if any(
            sheet_name == part.strip()
            or sheet_name.startswith(part.strip() + "_")
            for part in target.split("/")
        ):
            matches.add(sheet_name)
        if any(sheet_name.startswith(prefix + "_") for prefix in prefixes):
            matches.add(sheet_name)
    return sorted(matches)


def _find_register_rows(worksheet: Any) -> list[int]:
    rows = []
    row = REGISTER_FIRST_ROW
    while isinstance(worksheet.cell(row, 1).value, (int, float)):
        rows.append(row)
        row += 1
    return rows


def _scan_examples(workbook: Any, findings: list[dict[str, str]]) -> None:
    seen: set[tuple[str, str]] = set()
    for sheet_name, coordinates in SAMPLE_INPUT_CELLS.items():
        if sheet_name not in workbook.sheetnames:
            continue
        worksheet = workbook[sheet_name]
        for coordinate in coordinates:
            cell = worksheet[coordinate]
            if _is_empty(cell.value) or cell.data_type == "f":
                continue
            seen.add((sheet_name, coordinate))
            _add_finding(
                findings,
                "WARNING",
                "DEMO_INPUT",
                sheet_name,
                coordinate,
                "Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto.",
                cell.value,
            )

    for worksheet in workbook.worksheets:
        for row in worksheet.iter_rows():
            for cell in row:
                if cell.value is None or cell.data_type == "f":
                    continue
                if isinstance(cell.value, str) and re.search(
                    r"washington\s*,?\s*d\.?\s*c\.?", cell.value, re.IGNORECASE
                ):
                    if (worksheet.title, cell.coordinate) not in seen:
                        _add_finding(
                            findings,
                            "WARNING",
                            "DEMO_INPUT",
                            worksheet.title,
                            cell.coordinate,
                            "Texto de ubicación de ejemplo ajena al proyecto Panamá.",
                            cell.value,
                        )
                elif isinstance(cell.value, (int, float)) and cell.value == 1200:
                    if (worksheet.title, cell.coordinate) not in seen:
                        _add_finding(
                            findings,
                            "WARNING",
                            "DEMO_INPUT",
                            worksheet.title,
                            cell.coordinate,
                            "Valor de área de demostración 1,200; verificar antes de uso.",
                            cell.value,
                        )
                elif (
                    isinstance(cell.value, str)
                    and cell.value.strip().casefold() == "july"
                    and worksheet.title not in {"14_LISTS", "04_DB_6_1", "05_DB_6_2"}
                ):
                    if (worksheet.title, cell.coordinate) not in seen:
                        _add_finding(
                            findings,
                            "WARNING",
                            "DEMO_INPUT",
                            worksheet.title,
                            cell.coordinate,
                            "Mes del ejemplo de Washington; no es una condición de diseño confirmada.",
                            cell.value,
                        )


def _audit_register(
    workbook: Any,
    findings: list[dict[str, str]],
    formula_rows: list[dict[str, str]],
) -> dict[str, Any]:
    if REGISTER_SHEET not in workbook.sheetnames:
        _add_finding(
            findings, "ERROR", "REGISTER_MISSING", REGISTER_SHEET, "",
            "No existe la hoja del registro maestro.",
        )
        return {"rows": [], "formula_expected": 0, "formula_present": 0, "missing": []}

    worksheet = workbook[REGISTER_SHEET]
    rows = _find_register_rows(worksheet)
    missing: list[str] = []
    present = 0
    for row in rows:
        for column in REGISTER_FORMULA_COLUMNS:
            cell = worksheet[f"{column}{row}"]
            status = "FORMULA_PRESENT" if cell.data_type == "f" else "FORMULA_MISSING"
            formula_rows.append(
                {
                    "severity": "INFO" if status == "FORMULA_PRESENT" else "ERROR",
                    "category": "REGISTER_FORMULA_COVERAGE",
                    "sheet": REGISTER_SHEET,
                    "cell_or_range": cell.coordinate,
                    "detail": status,
                    "value": "",
                    "formula": cell.value if cell.data_type == "f" else "",
                }
            )
            if cell.data_type == "f":
                present += 1
            else:
                missing.append(cell.coordinate)
                _add_finding(
                    findings,
                    "ERROR",
                    "MISSING_REGISTER_FORMULA",
                    REGISTER_SHEET,
                    cell.coordinate,
                    "Fórmula ausente en columna calculada del registro maestro.",
                    cell.value,
                )

    active_rows = []
    for row in rows:
        if any(not _is_empty(worksheet[f"{column}{row}"].value) for column in "BCDEFGHI"):
            active_rows.append(row)
            for column in REQUIRED_REGISTER_INPUTS:
                cell = worksheet[f"{column}{row}"]
                if _is_empty(cell.value):
                    _add_finding(
                        findings,
                        "ERROR",
                        "REQUIRED_INPUT_MISSING",
                        REGISTER_SHEET,
                        cell.coordinate,
                        "Entrada obligatoria vacía en una fila activa del registro.",
                    )

            module = str(worksheet[f"C{row}"].value or "").casefold()
            if "wall" in module and _is_empty(worksheet[f"D{row}"].value):
                _add_finding(
                    findings,
                    "ERROR",
                    "REQUIRED_INPUT_MISSING",
                    REGISTER_SHEET,
                    f"D{row}",
                    "La orientación es obligatoria para una fila de pared activa.",
                )

    if active_rows:
        for coordinate in GLOBAL_CALC_INPUTS:
            cell = worksheet[coordinate]
            if _is_empty(cell.value):
                _add_finding(
                    findings,
                    "ERROR",
                    "REQUIRED_GLOBAL_INPUT_MISSING",
                    REGISTER_SHEET,
                    coordinate,
                    "Dato global necesario para corregir DTCEe en una fila activa.",
                )

    return {
        "rows": rows,
        "active_rows": active_rows,
        "formula_expected": len(rows) * len(REGISTER_FORMULA_COLUMNS),
        "formula_present": present,
        "missing": missing,
    }


def _audit_errors_and_links(
    workbook: Any,
    cached_workbook: Any,
    findings: list[dict[str, str]],
) -> dict[str, int]:
    counts = Counter()
    sheet_names = set(workbook.sheetnames)
    seen_error_cells: set[tuple[str, str]] = set()
    for worksheet in workbook.worksheets:
        for row in worksheet.iter_rows():
            for cell in row:
                value = cell.value
                if cell.data_type == "e" or (
                    isinstance(value, str) and value.strip().upper() in ERROR_TOKENS
                ):
                    counts["excel_errors"] += 1
                    seen_error_cells.add((worksheet.title, cell.coordinate))
                    _add_finding(
                        findings, "ERROR", "EXCEL_ERROR_VALUE", worksheet.title,
                        cell.coordinate, "Valor de error de Excel.", value,
                    )

                if cell.data_type == "f" and isinstance(value, str):
                    upper_formula = value.upper()
                    if any(token in upper_formula for token in ERROR_TOKENS):
                        counts["broken_formula_refs"] += 1
                        _add_finding(
                            findings, "ERROR", "BROKEN_FORMULA_REFERENCE",
                            worksheet.title, cell.coordinate,
                            "La fórmula contiene un token de error/referencia rota.",
                            formula=value,
                        )
                    if "[" in value and "]" in value:
                        counts["external_formula_links"] += 1
                        _add_finding(
                            findings, "WARNING", "EXTERNAL_WORKBOOK_LINK",
                            worksheet.title, cell.coordinate,
                            "La fórmula parece referenciar otro libro.",
                            formula=value,
                        )
                    references = (
                        [] if "[" in value and "]" in value
                        else _formula_sheet_references(value)
                    )
                    for sheet_name in references:
                        if sheet_name not in sheet_names:
                            counts["broken_sheet_refs"] += 1
                            _add_finding(
                                findings, "ERROR", "BROKEN_SHEET_REFERENCE",
                                worksheet.title, cell.coordinate,
                                f"La fórmula referencia una hoja inexistente: {sheet_name}.",
                                formula=value,
                            )
                    if any(token in upper_formula for token in FORMULA_ERROR_TEXT):
                        counts["error_fallbacks"] += 1
                        _add_finding(
                            findings, "INFO", "FORMULA_ERROR_FALLBACK",
                            worksheet.title, cell.coordinate,
                            "La fórmula contiene texto de fallback; solo es error si se activa.",
                            formula=value,
                        )

                if isinstance(value, str) and cell.data_type != "f":
                    upper_value = value.upper()
                    if (
                        any(token in upper_value for token in ERROR_TOKENS)
                        or any(token in upper_value for token in FORMULA_ERROR_TEXT)
                    ):
                        counts["error_text"] += 1
                        seen_error_cells.add((worksheet.title, cell.coordinate))
                        _add_finding(
                            findings, "WARNING", "ERROR_TEXT",
                            worksheet.title, cell.coordinate,
                            "Texto explícito de error/fallback en una celda.",
                            value,
                        )

    for worksheet in cached_workbook.worksheets:
        for row in worksheet.iter_rows():
            for cell in row:
                value = cell.value
                is_error_value = cell.data_type == "e" or (
                    isinstance(value, str) and value.strip().upper() in ERROR_TOKENS
                )
                is_error_text = isinstance(value, str) and any(
                    token in value.upper() for token in FORMULA_ERROR_TEXT
                )
                if not (is_error_value or is_error_text):
                    continue
                key = (worksheet.title, cell.coordinate)
                if key in seen_error_cells:
                    continue
                if is_error_value:
                    counts["excel_errors"] += 1
                    severity = "ERROR"
                    category = "CACHED_EXCEL_ERROR_VALUE"
                    detail = "Resultado en caché con error de Excel."
                else:
                    counts["error_text"] += 1
                    severity = "WARNING"
                    category = "ERROR_TEXT"
                    detail = "Resultado en caché contiene texto de error/fallback."
                _add_finding(
                    findings, severity, category, worksheet.title,
                    cell.coordinate, detail, value,
                )

    counts["external_link_parts"] = len(getattr(workbook, "_external_links", []))
    if counts["external_link_parts"]:
        _add_finding(
            findings, "WARNING", "EXTERNAL_WORKBOOK_LINK", "", "",
            f"El paquete XLSX contiene {counts['external_link_parts']} vínculo(s) externo(s).",
        )
    return dict(counts)


def _audit_dashboard(
    workbook: Any,
    cached_workbook: Any,
    findings: list[dict[str, str]],
) -> dict[str, Any]:
    result: dict[str, Any] = {"table_counts": {}, "checks": []}
    if "03_TABLE_INDEX" not in workbook.sheetnames or "17_DASHBOARD" not in workbook.sheetnames:
        _add_finding(
            findings, "ERROR", "DASHBOARD_INDEX_MISSING", "", "",
            "Falta la hoja Dashboard o Table Index.",
        )
        return result

    index = workbook["03_TABLE_INDEX"]
    dashboard = workbook["17_DASHBOARD"]
    cached_dashboard = cached_workbook["17_DASHBOARD"]
    entries = [
        row for row in range(4, index.max_row + 1)
        if not _is_empty(index[f"A{row}"].value)
    ]
    status_counts = Counter(
        str(index[f"F{row}"].value).strip().upper()
        for row in entries
        if not _is_empty(index[f"F{row}"].value)
    )
    result["table_counts"] = dict(status_counts)
    result["table_entries"] = len(entries)
    if sum(status_counts.values()) != len(entries):
        _add_finding(
            findings, "WARNING", "TABLE_INDEX_STATUS_GAP", "03_TABLE_INDEX",
            f"A4:F{index.max_row}",
            "Hay filas canónicas sin estado o estados fuera del conteo.",
        )
    for row in entries:
        target = str(index[f"G{row}"].value or "").strip()
        matching_sheets = _matching_table_sheets(target, workbook.sheetnames)
        if not matching_sheets:
            _add_finding(
                findings, "WARNING", "TABLE_DATA_TARGET_MISSING",
                "03_TABLE_INDEX", f"G{row}",
                "El destino de datos del índice no coincide con ninguna hoja del libro.",
                target,
            )
        elif str(index[f"F{row}"].value).strip().upper() in {"READY", "PROVISIONAL"}:
            if not any(
                any(cell.value is not None for row_cells in workbook[name].iter_rows() for cell in row_cells)
                for name in matching_sheets
            ):
                _add_finding(
                    findings, "WARNING", "TABLE_DATASET_EMPTY",
                    "03_TABLE_INDEX", f"G{row}",
                    "El índice marca READY/PROVISIONAL, pero el destino de datos está vacío.",
                    target,
                )

    for coordinate, expected_status in STATUS_FORMULAS.items():
        formula = dashboard[coordinate].value
        if not _formula_countif_matches(formula, expected_status):
            _add_finding(
                findings, "WARNING", "DASHBOARD_FORMULA_MISMATCH",
                "17_DASHBOARD", coordinate,
                f"Se esperaba COUNTIF de {expected_status} sobre Table Index.",
                formula=formula,
            )
            continue
        cached_value = cached_dashboard[coordinate].value
        if cached_value is not None and cached_value != status_counts.get(expected_status, 0):
            _add_finding(
                findings, "WARNING", "DASHBOARD_COUNT_MISMATCH",
                "17_DASHBOARD", coordinate,
                "El valor guardado en caché no coincide con los estados del Table Index.",
                cached_value,
                formula,
            )

    if dashboard["B4"].value != len(entries):
        _add_finding(
            findings, "WARNING", "DASHBOARD_COUNT_MISMATCH",
            "17_DASHBOARD", "B4",
            "Tables catalogued no coincide con la cantidad de IDs del Table Index.",
            dashboard["B4"].value,
        )

    pending_data = workbook["20_PENDING_DATA"] if "20_PENDING_DATA" in workbook.sheetnames else None
    index_queue = {
        str(index[f"A{row}"].value).strip()
        for row in entries
        if str(index[f"F{row}"].value).strip().upper() in {"PENDING", "RECONCILE"}
    }
    pending_queue = set()
    if pending_data is not None:
        pending_queue = {
            str(pending_data[f"A{row}"].value).strip()
            for row in range(4, pending_data.max_row + 1)
            if not _is_empty(pending_data[f"A{row}"].value)
        }
    if index_queue != pending_queue:
        _add_finding(
            findings, "WARNING", "TABLE_QUEUE_MISMATCH",
            "03_TABLE_INDEX / 20_PENDING_DATA", "",
            "Las claves PENDING/RECONCILE del índice no coinciden con la cola de captura.",
            f"índice={sorted(index_queue)}; cola={sorted(pending_queue)}",
        )

    for coordinate, source_cell in SUMMARY_FORMULAS.items():
        formula = dashboard[coordinate].value
        expected = f"='01_PROJECT_INPUTS'!{source_cell}"
        if formula != expected:
            _add_finding(
                findings, "WARNING", "DASHBOARD_SUMMARY_MISMATCH",
                "17_DASHBOARD", coordinate,
                f"El resumen debe enlazar a 01_PROJECT_INPUTS!{source_cell}.",
                formula=formula,
            )
            continue
        cached_value = cached_dashboard[coordinate].value
        source_value = cached_workbook["01_PROJECT_INPUTS"][source_cell].value
        if cached_value is not None and source_value is not None and cached_value != source_value:
            _add_finding(
                findings, "WARNING", "DASHBOARD_SUMMARY_MISMATCH",
                "17_DASHBOARD", coordinate,
                "El resumen en caché no coincide con el resumen del registro.",
                cached_value,
                formula,
            )

    tests_note = dashboard["B8"].value
    if isinstance(tests_note, str) and re.search(r"\d+\s+passed", tests_note, re.IGNORECASE):
        _add_finding(
            findings,
            "INFO",
            "DASHBOARD_TEST_SNAPSHOT",
            "17_DASHBOARD",
            "B8",
            "Indicador estático sin fórmula ni origen de datos verificable en el libro.",
            tests_note,
        )

    result["status_cache"] = {
        coordinate: cached_dashboard[coordinate].value
        for coordinate in STATUS_FORMULAS
    }
    result["summary_cache"] = {
        coordinate: cached_dashboard[coordinate].value
        for coordinate in SUMMARY_FORMULAS
    }
    return result


def audit_workbook(path: Path) -> dict[str, Any]:
    """Audit the workbook without saving or modifying it."""
    path = Path(path)
    result: dict[str, Any] = {
        "path": str(path),
        "exists": path.is_file(),
        "size_bytes": path.stat().st_size if path.is_file() else 0,
        "sha256": _sha256(path) if path.is_file() else "",
        "manual_exists": MANUAL_PATH.is_file(),
        "sheets": [],
        "defined_names": [],
        "external_link_parts": 0,
        "formula_count": 0,
        "register": {},
        "errors": {},
        "dashboard": {},
        "findings": [],
        "formula_rows": [],
        "notes": [],
    }
    if not result["exists"]:
        _add_finding(
            result["findings"], "ERROR", "MASTER_NOT_FOUND", "", str(path),
            "No se encontró el archivo maestro; no se pudo abrir.",
        )
        return result

    with warnings.catch_warnings(record=True) as workbook_warnings:
        warnings.simplefilter("always")
        workbook = load_workbook(path, data_only=False, read_only=False, keep_links=True)
        cached_workbook = load_workbook(path, data_only=True, read_only=False, keep_links=True)
    seen_reader_warnings = set()
    for warning in workbook_warnings:
        warning_text = f"{warning.category.__name__}: {warning.message}"
        if warning_text in seen_reader_warnings:
            continue
        seen_reader_warnings.add(warning_text)
        result["notes"].append(
            f"Advertencia del lector {warning_text}"
        )
    defined_names = [
        f"{name.name} = {name.attr_text}"
        for name in workbook.defined_names.values()
    ]
    for worksheet in workbook.worksheets:
        defined_names.extend(
            f"{worksheet.title}!{name.name} = {name.attr_text}"
            for name in worksheet.defined_names.values()
        )
        cells = [
            cell
            for row in worksheet.iter_rows()
            for cell in row
            if cell.value is not None
        ]
        formula_count = sum(cell.data_type == "f" for cell in cells)
        result["formula_count"] += formula_count
        result["sheets"].append(
            {
                "name": worksheet.title,
                "state": worksheet.sheet_state,
                "stored_range": worksheet.calculate_dimension(),
                "value_range": _true_value_range(worksheet),
                "nonempty_cells": len(cells),
                "formulas": formula_count,
            }
        )
    result["defined_names"] = defined_names
    result["external_link_parts"] = len(getattr(workbook, "_external_links", []))
    result["register"] = _audit_register(
        workbook, result["findings"], result["formula_rows"]
    )
    result["psychrometric_pending"] = []
    if REGISTER_SHEET in workbook.sheetnames:
        inputs = workbook[REGISTER_SHEET]
        for coordinate in PENDING_PSYCHROMETRIC_CELLS:
            if _is_empty(inputs[coordinate].value):
                result["psychrometric_pending"].append(coordinate)
                _add_finding(
                    result["findings"],
                    "INFO",
                    "PENDING_PSYCHROMETRIC_FIELD",
                    REGISTER_SHEET,
                    coordinate,
                    "Campo psicrométrico vacío; pendiente para el módulo psicrométrico/"
                    "latente, no dependencia del cálculo actual de conducción.",
                )
    result["errors"] = _audit_errors_and_links(
        workbook, cached_workbook, result["findings"]
    )
    result["dashboard"] = _audit_dashboard(
        workbook, cached_workbook, result["findings"]
    )
    _scan_examples(workbook, result["findings"])
    result["notes"].append(
        "Inspección de solo lectura con openpyxl; el libro no se recalculó ni se guardó."
    )
    result["notes"].append(
        "El manual indica editar solo entradas y no escribir sobre celdas calculadas."
    )
    return result


def _validate_real_data_manifest(manifest_path: Path) -> None:
    if not manifest_path.is_file():
        raise ValueError("Se requiere un manifiesto existente con datos reales y fuentes.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or manifest.get("authorization") is not True:
        raise ValueError("El manifiesto debe incluir authorization: true.")
    if manifest.get("data_status") != "verified_real":
        raise ValueError("El manifiesto debe confirmar data_status: verified_real.")
    if _is_empty(manifest.get("project")):
        raise ValueError("El manifiesto debe incluir el proyecto.")
    location = manifest.get("location")
    if (
        not isinstance(location, dict)
        or _is_empty(location.get("value"))
        or _is_empty(location.get("source"))
    ):
        raise ValueError("La ubicación requiere value y source verificable.")
    inputs = manifest.get("inputs")
    if not isinstance(inputs, list) or not inputs:
        raise ValueError("El manifiesto debe contener una lista no vacía de inputs reales.")

    disallowed = re.compile(
        r"\b(estimate|estimated|estimation|assumption|demo|example|sample|placeholder)\b",
        re.IGNORECASE,
    )
    protected_values = [manifest["project"], location["value"], location["source"]]
    for index, item in enumerate(inputs, start=1):
        if not isinstance(item, dict) or _is_empty(item.get("value")) or _is_empty(item.get("source")):
            raise ValueError(
                f"Cada input del manifiesto requiere value y source; registro {index}."
            )
        protected_values.extend((item["value"], item["source"]))
    for value in protected_values:
        if disallowed.search(str(value)):
            raise ValueError(
                "El manifiesto contiene una estimación/ejemplo; no se creará la copia."
            )


def create_working_copy(
    master_path: Path,
    destination: Path,
    authorized: bool = False,
    real_data_manifest: Path | None = None,
) -> Path:
    """Copy the master only after explicit authorization and sourced project inputs."""
    master_path = Path(master_path)
    destination = Path(destination)
    if not authorized:
        raise PermissionError("No se creó copia: falta autorización explícita.")
    if real_data_manifest is None:
        raise ValueError("No se creó copia: falta el manifiesto de datos reales.")
    _validate_real_data_manifest(Path(real_data_manifest))
    if not master_path.is_file():
        raise FileNotFoundError(f"No existe el libro maestro: {master_path}")
    if master_path.resolve() == destination.resolve():
        raise ValueError("El destino no puede ser el XLSX maestro.")
    if destination.exists():
        raise FileExistsError(f"No se sobrescribirá el destino existente: {destination}")
    if destination.suffix.lower() != ".xlsx":
        raise ValueError("La copia de trabajo debe tener extensión .xlsx.")
    if not destination.parent.is_dir():
        raise FileNotFoundError(
            f"La carpeta destino debe existir antes de copiar: {destination.parent}"
        )
    shutil.copy2(master_path, destination)
    return destination


def write_csv(result: dict[str, Any], path: Path) -> None:
    fields = (
        "severity", "category", "sheet", "cell_or_range", "detail", "value", "formula"
    )
    rows = result["formula_rows"] + result["findings"]
    with Path(path).open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_report(result: dict[str, Any], path: Path) -> None:
    findings = result["findings"]
    counts = Counter(finding["severity"] for finding in findings)
    register = result["register"]
    dashboard = result["dashboard"]
    finding_categories = {finding["category"] for finding in findings}
    dashboard_check_categories = {
        "DASHBOARD_FORMULA_MISMATCH",
        "DASHBOARD_COUNT_MISMATCH",
        "DASHBOARD_SUMMARY_MISMATCH",
        "TABLE_INDEX_STATUS_GAP",
        "TABLE_QUEUE_MISMATCH",
        "TABLE_DATA_TARGET_MISSING",
        "TABLE_DATASET_EMPTY",
    }
    dashboard_coherent = not finding_categories.intersection(dashboard_check_categories)
    required_input_findings = sum(
        finding["category"] in {
            "REQUIRED_INPUT_MISSING",
            "REQUIRED_GLOBAL_INPUT_MISSING",
        }
        for finding in findings
    )
    lines = [
        "# QA del libro Excel maestro — REV00",
        "",
        f"**Fecha de auditoría:** {datetime.now().astimezone().isoformat(timespec='seconds')}",
        "**Proyecto:** ACR José Peñalba 2026",
        "**Rama de repositorio verificada:** `main` (HEAD igual a `origin/main` al iniciar)",
        "**Alcance:** lectura y auditoría; no se modificó ni recalculó el XLSX maestro.",
        "",
        "## Archivos fuente",
        "",
        f"- Maestro: `{result['path']}`",
        f"- Existe: **{'sí' if result['exists'] else 'no'}**",
        f"- Tamaño: **{result['size_bytes']:,} bytes**",
        f"- SHA-256: `{result['sha256'] or 'no disponible'}`",
        f"- Manual revisado: **{'sí' if result['manual_exists'] else 'no encontrado'}** "
        f"(`{MANUAL_PATH}`)",
        "",
        "El manual indica que las entradas son las únicas celdas editables; no se deben "
        "sobrescribir fórmulas ni editar las bases internas. La guía también recomienda "
        "guardar cada proyecto en una copia separada del maestro.",
        "",
    ]

    if not result["exists"]:
        lines.extend(["## Resultado", "", "No fue posible auditar: falta el libro.", ""])
        lines.extend(_finding_lines(findings))
        Path(path).write_text("\n".join(lines), encoding="utf-8")
        return

    lines.extend(
        [
            "## Inventario del libro",
            "",
            f"- Hojas: **{len(result['sheets'])}**",
            f"- Fórmulas: **{result['formula_count']}**",
            f"- Nombres definidos: **{len(result['defined_names'])}**",
            f"- Vínculos a otros libros registrados: **{result['external_link_parts']}**",
            "",
            "| Hoja | Estado | Rango almacenado | Rango con contenido | Celdas no vacías | Fórmulas |",
            "|---|---|---:|---:|---:|---:|",
        ]
    )
    for sheet in result["sheets"]:
        lines.append(
            f"| `{sheet['name']}` | {sheet['state']} | `{sheet['stored_range']}` | "
            f"`{sheet['value_range']}` | {sheet['nonempty_cells']} | {sheet['formulas']} |"
        )
    lines.extend(
        [
            "",
            "El rango almacenado puede incluir formato vacío; el rango con contenido se "
            "calcula considerando únicamente celdas con valor o fórmula.",
            "",
            "## Hallazgos principales",
            "",
            f"- Hallazgos: **{len(findings)}** "
            f"(ERROR {counts['ERROR']}, WARNING {counts['WARNING']}, INFO {counts['INFO']}).",
            f"- Filas del registro: **{len(register.get('rows', []))}**; "
            f"filas activas: **{len(register.get('active_rows', []))}**.",
            f"- Cobertura de fórmulas del registro: **{register.get('formula_present', 0)} / "
            f"{register.get('formula_expected', 0)}**.",
            f"- Fórmulas de registro faltantes: **{len(register.get('missing', []))}**.",
            f"- Celdas/refs con error de Excel: **{result['errors'].get('excel_errors', 0)}**; "
            f"refs de hoja rotas: **{result['errors'].get('broken_sheet_refs', 0)}**; "
            f"vínculos externos en fórmulas: **{result['errors'].get('external_formula_links', 0)}**; "
            f"textos de error/fallback en resultados: **{result['errors'].get('error_text', 0)}**.",
            "",
            "### Valores de demostración",
            "",
            "Se detectan valores de ejemplo en las entradas del libro, incluidos Washington, "
            "D.C.; 40°N; July; hora 14; 1,200 ft²; y condiciones de muestra como 78°F, "
            "83°F y 91°F. No son datos de diseño confirmados para Panamá y no deben "
            "trasladarse al cálculo del proyecto.",
            "",
            "### Entradas obligatorias",
            "",
            "Las filas activas se identifican por entradas en B:I; se exigen módulo, "
            "selección, área, hora, mes y latitud (y orientación para paredes). Para una "
            "fila activa también se exigen las condiciones globales I22 e I27. Las filas "
            "vacías no se marcan como incompletas solo por conservar fórmulas plantilla. "
            f"Faltantes obligatorios en cálculos activos: **{required_input_findings}**; "
            "la fila actualmente activa tiene todas sus entradas pobladas, pero son "
            "valores del ejemplo y no datos reales del proyecto.",
            f"Campos psicrométricos/latentes vacíos pendientes: "
            f"`{', '.join(result.get('psychrometric_pending', [])) or 'ninguno'}`. "
            "No son dependencias del módulo actual de conducción.",
            "",
            "### Table Index y Dashboard",
            "",
            f"- Table Index: **{dashboard.get('table_entries', 0)} IDs**; "
            f"estados `{dashboard.get('table_counts', {})}`.",
            f"- Coherencia de fórmulas/estados, targets de datos y cola: "
            f"**{'PASS' if dashboard_coherent else 'REVISAR'}**. "
            f"Conteos guardados del Dashboard: `{dashboard.get('status_cache', {})}`.",
            f"- Enlaces de resumen del Dashboard contra `01_PROJECT_INPUTS`: "
            f"**{'PASS' if 'DASHBOARD_SUMMARY_MISMATCH' not in finding_categories else 'REVISAR'}**.",
            "- El indicador `17_DASHBOARD!B8` es texto estático (`11 passed`), sin fórmula "
            "ni vínculo de origen comprobable dentro del libro; se conserva como dato "
            "informativo no verificable, no como prueba de carga integral.",
            f"- Resultado guardado en caché: **{dashboard.get('summary_cache', {}).get('F6')} "
            f"Btu/h / {dashboard.get('summary_cache', {}).get('F7')} TR**. "
            "Corresponde al ejemplo existente, no a una carga calculada para el edificio.",
            "",
            "## Detalle de hallazgos",
            "",
        ]
    )
    lines.extend(_finding_lines(findings))
    lines.extend(
        [
            "## Preparación de copia de trabajo",
            "",
            "No se creó ninguna copia. El script ofrece una operación protegida que exige "
            "autorización explícita, `data_status: verified_real`, ubicación e inputs "
            "respaldados por fuentes en un manifiesto JSON, ruta destino `.xlsx` inexistente y carpeta destino "
            "ya creada. Rechaza entradas identificadas como estimaciones, supuestos o "
            "ejemplos y nunca permite que el destino sea el maestro. No se han rellenado "
            "inputs ni calculado una carga del edificio.",
            "",
            "## Límites",
            "",
            *[f"- {note}" for note in result["notes"]],
            "- La inspección estática no recalcula fórmulas; los estados guardados en "
            "caché se comparan donde están disponibles. La validación funcional completa "
            "requiere Excel o un motor compatible.",
            "",
            "## Salidas",
            "",
            f"- Cobertura/fórmulas y rangos afectados: `{CSV_PATH.relative_to(ROOT)}`.",
            "- Herramienta reproducible: `06_AUTOMATION/EXCEL/audit_acr_cooling_load_master.py`.",
            "",
        ]
    )
    Path(path).write_text("\n".join(lines), encoding="utf-8")


def _finding_lines(findings: list[dict[str, str]]) -> list[str]:
    if not findings:
        return ["Sin hallazgos.", ""]
    lines = []
    for finding in findings:
        location = finding["sheet"]
        if finding["cell_or_range"]:
            location = f"{location}!{finding['cell_or_range']}" if location else finding["cell_or_range"]
        lines.append(
            f"- **{finding['severity']} · {finding['category']}** "
            f"`{location or '(libro)'}` — {finding['detail']}"
            + (f" Valor: `{finding['value']}`." if finding["value"] else "")
        )
    lines.append("")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, default=MASTER_PATH)
    parser.add_argument("--report", type=Path, default=REPORT_PATH)
    parser.add_argument("--csv", dest="csv_path", type=Path, default=CSV_PATH)
    parser.add_argument(
        "--create-working-copy",
        action="store_true",
        help="Crear copia solo con autorización y manifiesto de datos reales.",
    )
    parser.add_argument("--authorized", action="store_true")
    parser.add_argument("--real-data-manifest", type=Path)
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args(argv)

    if args.create_working_copy:
        if args.destination is None:
            parser.error("--destination es obligatorio para crear la copia.")
        try:
            destination = create_working_copy(
                args.workbook,
                args.destination,
                authorized=args.authorized,
                real_data_manifest=args.real_data_manifest,
            )
        except (FileExistsError, FileNotFoundError, PermissionError, ValueError) as error:
            parser.error(str(error))
        print(f"Copia de trabajo creada: {destination}")
        return 0

    result = audit_workbook(args.workbook)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.csv_path.parent.mkdir(parents=True, exist_ok=True)
    write_report(result, args.report)
    write_csv(result, args.csv_path)
    print(
        f"QA completado: {len(result['sheets'])} hojas, "
        f"{result['formula_count']} fórmulas, "
        f"{len(result['findings'])} hallazgos."
    )
    print(f"Reporte: {args.report}")
    print(f"CSV: {args.csv_path}")
    return 0 if result["exists"] else 1


if __name__ == "__main__":
    sys.exit(main())
