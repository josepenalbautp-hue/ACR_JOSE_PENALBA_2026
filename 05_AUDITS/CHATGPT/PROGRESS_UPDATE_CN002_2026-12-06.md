# PROGRESS UPDATE — CN-002 — ACR SECOND FLOOR

**Date:** 2026-12-06  
**Repository:** josepenalbautp-hue/ACR_JOSE_PENALBA_2026  
**Branch:** main  
**Status:** Controlled partial progress update

## Global progress

**Current verified progress: 12%** (previous baseline: 11%; net increase: 1 percentage point).

## Credit basis

| Work package | Weight credited | Evidence | Limit |
|---|---:|---|---|
| Repository structure, source organization, and scope correction | 10% | Current repository structure and SECOND FLOOR controlling documents | Does not represent engineering calculations |
| Preliminary Excel master inspection | 1% | Copilot static QA report and formula-coverage CSV | No project-load recalculation; master workbook unchanged |
| Initial SECOND FLOOR CAD inventory | 1% | AutoCAD Assistant layer/block/entity inventories; Claude room-geometry and layer/block CSVs; visual inspection of the SECOND FLOOR overview/sectors | Partial credit only: room boundaries/classes are inferred, geometry is in drawing units, actual unit scale remains unresolved, room names/occupancy/heights/north and final PDF–DXF reconciliation remain open |
| Cooling load | 0% | No project room load calculation exists | Not started |
| Psychrometrics | 0% | No project state table or process chart exists | Not started |
| Duct sizing and airflow | 0% | No project duct schedule or verified CFM exists | Not started |
| Diffuser selection | 0% | Catalogues are reference sources only; no terminal CFM selection exists | Not started |
| AHU/UMA selection | 0% | New Johnson and YSM catalogues are available, but there is no load/CFM/ESP basis | Not selected |
| Consolidated PDF / QA | 0% | No final report exists | Not started |

## New evidence incorporated

1. Preliminary geometry extraction for SECOND FLOOR: 35 candidate cells and 17 excluded wall-body components, all retained in drawing units. Candidate classifications are not approved room names or final floor areas.
2. The current AutoCAD entity CSV has one header row followed by data; the previously suspected duplicate header is not present in the current remote file.
3. The two additional catalogues are versioned: CATALOGO DE UMA JOHNSON.pdf and CM_YSM_Air_Handling_Unit_Catalogue_(1).pdf.
4. Grok's initial method-review summary has been imported under a normalized .md filename. It is not a numerical calculation or an approval of project inputs.
5. Student-confirmed site data: hotel in Los Santos Province, Azuero, Panama. Municipality/corregimiento, exact site location, coordinates and altitude remain pending.

## Explicit non-credit items

PDF rasterization, prompts, branch deletion, catalogue uploads, and repository housekeeping do not themselves earn engineering progress. No room area has been converted to ft², no load has been accepted, no CFM has been balanced, and no duct/diffuser/UMA selection has been completed.

## Next engineering gate

Close the room inventory and establish a defensible geometric unit conversion and site locality. Then calculate room-by-room sensible/latent/total loads. Proceed to psychrometrics, airflow, duct schedule, diffuser schedule and AHU selection only from those reconciled results.
