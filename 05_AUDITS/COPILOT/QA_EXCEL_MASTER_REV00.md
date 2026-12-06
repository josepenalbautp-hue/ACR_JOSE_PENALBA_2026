# QA del libro Excel maestro — REV00

**Fecha de auditoría:** 2026-12-06T09:44:48-05:00
**Proyecto:** ACR José Peñalba 2026
**Rama de repositorio verificada:** `main` (HEAD igual a `origin/main` al iniciar)
**Alcance:** lectura y auditoría; no se modificó ni recalculó el XLSX maestro.

## Archivos fuente

- Maestro: `C:\Users\josep\Downloads\ELECTROMECÁNICA\SEMESTRE 2 2026\air conditioning and refrigeration\ACR_JOSE_PENALBA_2026\04_STANDARDS_AND_REGULATIONS\EXCEL\Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx`
- Existe: **sí**
- Tamaño: **313,309 bytes**
- SHA-256: `b09070b9e3a019084454cbaa3c6346d84446edab80aa54e7d5adcab4d8ac45cd`
- Manual revisado: **sí** (`C:\Users\josep\Downloads\ELECTROMECÁNICA\SEMESTRE 2 2026\air conditioning and refrigeration\ACR_JOSE_PENALBA_2026\04_STANDARDS_AND_REGULATIONS\EXCEL\MANUAL DE USO DEL EXCEL MAESTRO.docx`)

El manual indica que las entradas son las únicas celdas editables; no se deben sobrescribir fórmulas ni editar las bases internas. La guía también recomienda guardar cada proyecto en una copia separada del maestro.

## Inventario del libro

- Hojas: **21**
- Fórmulas: **356**
- Nombres definidos: **0**
- Vínculos a otros libros registrados: **0**

| Hoja | Estado | Rango almacenado | Rango con contenido | Celdas no vacías | Fórmulas |
|---|---|---:|---:|---:|---:|
| `00_README` | visible | `A1:AF200` | `A1:B14` | 26 | 0 |
| `01_PROJECT_INPUTS` | visible | `A1:AF200` | `A1:S51` | 299 | 88 |
| `02_COMMERCIAL_FORM` | visible | `A1:AF200` | `A1:M49` | 100 | 13 |
| `03_TABLE_INDEX` | visible | `A1:AF200` | `A1:K23` | 227 | 0 |
| `04_DB_6_1` | visible | `A1:AF917` | `A1:AC917` | 3940 | 0 |
| `05_DB_6_2` | visible | `A1:AF200` | `A1:AF60` | 1826 | 56 |
| `06_VALIDATION` | visible | `A1:AF200` | `A1:H9` | 57 | 6 |
| `07_CELL_DOCUMENTATION` | visible | `A1:AF200` | `A1:G46` | 275 | 0 |
| `08_STAGE1_6_1` | visible | `A1:H29` | `A1:H25` | 83 | 15 |
| `09_DB_6_3` | visible | `A1:K70` | `A1:K61` | 640 | 0 |
| `10_DB_6_4` | visible | `A1:P60` | `A1:P60` | 914 | 56 |
| `11_EXAMPLES_6_1_6_2` | visible | `A1:F41` | `A1:F41` | 162 | 25 |
| `12_VALIDATION_6_2_6_4` | visible | `A1:H12` | `A1:H12` | 81 | 0 |
| `13_AUTO_WALL_ROOF` | visible | `A1:Q45` | `A1:M33` | 143 | 45 |
| `14_LISTS` | visible | `A1:R94` | `A1:R94` | 350 | 0 |
| `15_DB_6_2_NORMALIZED` | visible | `A1:F1345` | `A1:F1345` | 8070 | 0 |
| `16_DB_6_4_NORMALIZED` | visible | `A1:F729` | `A1:F729` | 4374 | 0 |
| `17_DASHBOARD` | visible | `A1:H20` | `A1:H19` | 72 | 11 |
| `18_EXAMPLES_6_3_6_17` | visible | `A1:G22` | `A1:G22` | 140 | 13 |
| `19_SOLAR_VISUAL` | visible | `A1:H18` | `A1:H18` | 86 | 28 |
| `20_PENDING_DATA` | visible | `A1:J20` | `A1:J19` | 159 | 0 |

El rango almacenado puede incluir formato vacío; el rango con contenido se calcula considerando únicamente celdas con valor o fórmula.

## Hallazgos principales

- Hallazgos: **62** (ERROR 0, WARNING 39, INFO 23).
- Filas del registro: **12**; filas activas: **1**.
- Cobertura de fórmulas del registro: **84 / 84**.
- Fórmulas de registro faltantes: **0**.
- Celdas/refs con error de Excel: **0**; refs de hoja rotas: **0**; vínculos externos en fórmulas: **0**; textos de error/fallback en resultados: **0**.

### Valores de demostración

Se detectan valores de ejemplo en las entradas del libro, incluidos Washington, D.C.; 40°N; July; hora 14; 1,200 ft²; y condiciones de muestra como 78°F, 83°F y 91°F. No son datos de diseño confirmados para Panamá y no deben trasladarse al cálculo del proyecto.

### Entradas obligatorias

Las filas activas se identifican por entradas en B:I; se exigen módulo, selección, área, hora, mes y latitud (y orientación para paredes). Para una fila activa también se exigen las condiciones globales I22 e I27. Las filas vacías no se marcan como incompletas solo por conservar fórmulas plantilla. Faltantes obligatorios en cálculos activos: **0**; la fila actualmente activa tiene todas sus entradas pobladas, pero son valores del ejemplo y no datos reales del proyecto.
Campos psicrométricos/latentes vacíos pendientes: `B30, I25, I30`. No son dependencias del módulo actual de conducción.

### Table Index y Dashboard

- Table Index: **20 IDs**; estados `{'READY': 1, 'PROVISIONAL': 3, 'PENDING': 15, 'RECONCILE': 1}`.
- Coherencia de fórmulas/estados, targets de datos y cola: **PASS**. Conteos guardados del Dashboard: `{'B5': 1, 'B6': 15, 'B7': 1, 'B11': 1, 'B12': 3, 'B13': 15, 'B14': 1}`.
- Enlaces de resumen del Dashboard contra `01_PROJECT_INPUTS`: **PASS**.
- El indicador `17_DASHBOARD!B8` es texto estático (`11 passed`), sin fórmula ni vínculo de origen comprobable dentro del libro; se conserva como dato informativo no verificable, no como prueba de carga integral.
- Resultado guardado en caché: **4300.8 Btu/h / 0.3584 TR**. Corresponde al ejemplo existente, no a una carga calculada para el edificio.

## Detalle de hallazgos

- **INFO · PENDING_PSYCHROMETRIC_FIELD** `01_PROJECT_INPUTS!B30` — Campo psicrométrico vacío; pendiente para el módulo psicrométrico/latente, no dependencia del cálculo actual de conducción.
- **INFO · PENDING_PSYCHROMETRIC_FIELD** `01_PROJECT_INPUTS!I25` — Campo psicrométrico vacío; pendiente para el módulo psicrométrico/latente, no dependencia del cálculo actual de conducción.
- **INFO · PENDING_PSYCHROMETRIC_FIELD** `01_PROJECT_INPUTS!I30` — Campo psicrométrico vacío; pendiente para el módulo psicrométrico/latente, no dependencia del cálculo actual de conducción.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S34` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S35` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S36` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S37` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S38` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S39` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S40` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S41` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S42` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S43` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S44` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `01_PROJECT_INPUTS!S45` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `13_AUTO_WALL_ROOF!K14` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `13_AUTO_WALL_ROOF!B15` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `13_AUTO_WALL_ROOF!K18` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `13_AUTO_WALL_ROOF!B19` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `13_AUTO_WALL_ROOF!B20` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `13_AUTO_WALL_ROOF!K21` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · FORMULA_ERROR_FALLBACK** `13_AUTO_WALL_ROOF!K22` — La fórmula contiene texto de fallback; solo es error si se activa.
- **INFO · DASHBOARD_TEST_SNAPSHOT** `17_DASHBOARD!B8` — Indicador estático sin fórmula ni origen de datos verificable en el libro. Valor: `11 passed`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!B22` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `Commercial Cooling Load Automation`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!B23` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `Washington, D.C.`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!B24` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `Local comercial de prueba`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!B27` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `40`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!B28` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `July`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!B29` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `14`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I22` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `78`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I23` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `67`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I24` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `50`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I26` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `18`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I27` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `83`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I28` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `91`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I29` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `74`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!F34` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `1200`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!G34` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `14`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!H34` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `July`.
- **WARNING · DEMO_INPUT** `01_PROJECT_INPUTS!I34` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `40`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B4` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `SC-09-P`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B5` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `14`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B6` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `1200`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B7` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `Julio`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B8` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `40`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B9` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `1`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B10` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `78`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B11` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `83`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!B12` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `1`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K4` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `WB03-19`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K5` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `S`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K6` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `16`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K7` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `2200`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K8` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `Junio`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K9` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `40`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K10` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `1`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K11` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `76`.
- **WARNING · DEMO_INPUT** `13_AUTO_WALL_ROOF!K12` — Entrada conocida del ejemplo/manual; no es dato confirmado del proyecto. Valor: `78`.
- **WARNING · DEMO_INPUT** `11_EXAMPLES_6_1_6_2!F7` — Texto de ubicación de ejemplo ajena al proyecto Panamá. Valor: `Washington DC ~38°N; ejemplo usa 40°N.`.
- **WARNING · DEMO_INPUT** `11_EXAMPLES_6_1_6_2!B15` — Valor de área de demostración 1,200; verificar antes de uso. Valor: `1200`.
- **WARNING · DEMO_INPUT** `11_EXAMPLES_6_1_6_2!C15` — Valor de área de demostración 1,200; verificar antes de uso. Valor: `1200`.
- **WARNING · DEMO_INPUT** `19_SOLAR_VISUAL!B7` — Mes del ejemplo de Washington; no es una condición de diseño confirmada. Valor: `July`.

## Preparación de copia de trabajo

No se creó ninguna copia. El script ofrece una operación protegida que exige autorización explícita, `data_status: verified_real`, ubicación e inputs respaldados por fuentes en un manifiesto JSON, ruta destino `.xlsx` inexistente y carpeta destino ya creada. Rechaza entradas identificadas como estimaciones, supuestos o ejemplos y nunca permite que el destino sea el maestro. No se han rellenado inputs ni calculado una carga del edificio.

## Límites

- Advertencia del lector UserWarning: Data Validation extension is not supported and will be removed
- Inspección de solo lectura con openpyxl; el libro no se recalculó ni se guardó.
- El manual indica editar solo entradas y no escribir sobre celdas calculadas.
- La inspección estática no recalcula fórmulas; los estados guardados en caché se comparan donde están disponibles. La validación funcional completa requiere Excel o un motor compatible.

## Salidas

- Cobertura/fórmulas y rangos afectados: `05_AUDITS\COPILOT\EXCEL_FORMULA_COVERAGE_REV00.csv`.
- Herramienta reproducible: `06_AUTOMATION/EXCEL/audit_acr_cooling_load_master.py`.
