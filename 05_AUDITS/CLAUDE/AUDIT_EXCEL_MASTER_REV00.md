# AUDIT_EXCEL_MASTER_REV00 — Auditoría independiente del libro maestro HVAC

| Campo | Valor |
|---|---|
| Fecha | 2026-12-06 |
| Objeto | `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` |
| SHA-256 del objeto | `b09070b9e3a019084454cbaa3c6346d84446edab80aa54e7d5adcab4d8ac45cd` |
| Metadatos del libro | creado 2026-09-23T01:57Z, última modificación 2026-09-23T16:40Z (autor Jose Penalba); 21 hojas visibles, 21 tablas, 1 gráfico, sin macros, sin nombres definidos, sin vínculos externos |
| Documentos revisados | `MANUAL_DE_USO_DEL_EXCEL_MAESTRO.docx`, `cooling-load-automation-starter_architecture.docx` |
| Fuentes contrastadas | Pita, *Air Conditioning Principles and Systems* (EN, PDF 544 p.) y *Aire Acondicionado* (ES, PDF 556 p.); Excel histórico `Calculo_de_carga__PROYECTO__-_Alejandro_Pinto_xlsb.xlsx` |
| Estado | **REV00 — preliminar.** Solo lectura: el maestro no se modificó. Las pruebas de recálculo se hicieron en copias de trabajo fuera del repositorio. |
| Entregables hermanos | `EXCEL_FORMULA_MAP_REV00.csv` (837 filas), `PROJECT_WORKBOOK_IMPLEMENTATION_PLAN_REV00.md` |

## 0. Resumen ejecutivo

**Veredicto:** el maestro **no debe usarse todavía como base de un cálculo de proyecto**. La mecánica (selección → lookup → corrección → carga) es coherente y la ecuación de corrección coincide con la edición en español. Pero los *datos* de las Tablas 6.1 y 6.4 contienen errores de transcripción que las pruebas PASS actuales no pueden detectar, porque esas pruebas solo ejercitan los 11 valores que usa el ejemplo de demostración.

| Severidad | IDs | Tema |
|---|---|---|
| Crítico | AUD-01, 02, 03 | Datos fuente mal alineados o mal transcritos (Tablas 6.1 y 6.4), heredados del Excel de Alejandro |
| Alto | AUD-04, 05, 06, 07 | Cero silencioso en lookups; t0 tecleado; READY/PASS sin evidencia; estados PASS tecleados |
| Medio | AUD-08 a 12, 14, 16, 17 | Dato horario erróneo, fórmula oculta bajo merge, resúmenes incoherentes, validaciones desplazadas, formulario esqueleto, índice incompleto, demo visible como resultado |
| Bajo | AUD-13, 15 | Copias estáticas, constantes literales, valores esperados guardados como texto |

Lo que **sí** está bien: 57 construcciones de la Tabla 6.3 únicas y alineadas con `14_LISTS`; `15_DB_6_2_NORMALIZED` coincide valor a valor con `05_DB_6_2` (1 344 filas); la banda 8 °N de la Tabla 6.4 coincide con la fuente; las constantes 78 °F y 85 °F y sus signos son correctos; el ejemplo 6.1 (ES) y 6.2 (ES) se reproducen dentro del redondeo del libro.

## 1. Método, niveles de evidencia y límites

Cada observación indica su nivel de evidencia:

- **[XML]** leído directamente del paquete `.xlsx` (fórmulas, validaciones x14, merges, tablas). Se leyó el XML porque `openpyxl` omite las validaciones x14 y las celdas dentro de un merge.
- **[RECALC]** probado recalculando una copia de trabajo con LibreOffice (`scratch/test_silent_zero.xlsx`; ver Anexo C).
- **[FUENTE]** contrastado con la página escaneada de Pita (ver Anexo A para el mapa de páginas).
- **[LECTURA]** deducido de leer la fórmula o la estructura, sin prueba ejecutada.

**Límites declarados.** (1) Los PDF de Pita son escaneos sin capa de texto; las cifras se leyeron visualmente (130–220 dpi) y las discrepancias deben confirmarse con la copia del profesor. (2) No se abrió el libro en Excel de escritorio. (3) La suite Python citada por el libro (`11 passed`) no fue entregada. (4) Tabla 6.2 y Tabla 6.3 **no** se contrastaron con la fuente (solo consistencia interna). (5) De la Tabla 6.4 no se compararon las latitudes 24 y 32. (6) `19_SOLAR_VISUAL` y el gráfico de `17_DASHBOARD` solo se revisaron a nivel de fórmulas.

## 2. Inventario (punto 1)

### 2.1 Hojas

| Hoja | Rango con contenido | Contenido principal | Fórmulas | Tablas | Validaciones | Rol |
|---|---|---|---|---|---|---|
| 00_README | A1:B14 | Texto de control | 0 | — | — | Documentación |
| 01_PROJECT_INPUTS | A1:S51 | Entradas maestras, 12 filas de elementos, resumen | 88 | Tabla2, Tabla3 | 7 x14 | **Entrada + cálculo** |
| 02_COMMERCIAL_FORM | A1:M49 | Formulario comercial (esqueleto) | 13 | Tabla5, 6, 7 | — | Reporte |
| 03_TABLE_INDEX | A1:K23 | Registro canónico de 20 tablas | 0 | — | — | Trazabilidad |
| 04_DB_6_1 | A1:AC917 | 36 selecciones + 864 CLTD horarios | 0 | Tabla4, Tabla1 | — | **Dato fuente** |
| 05_DB_6_2 | A1:AF60 | Tabla 6.2 ancha (56 grupo×orientación) | 56 (solo claves) | Tabla11 | — | Dato fuente (huérfano) |
| 06_VALIDATION | A1:H9 | 6 pruebas Etapa 1 | 6 | Tabla8 | — | Estado |
| 07_CELL_DOCUMENTATION | A1:G46 | Documentación de celdas | 0 | Tabla9 | — | Documentación |
| 08_STAGE1_6_1 | A1:H25 | Banco de pruebas Tabla 6.1 | 16 (1 oculta) | Tabla10, Tabla12 | 1 | Cálculo/prueba |
| 09_DB_6_3 | A1:K61 | 57 construcciones de pared | 0 | Tabla13 | — | **Dato fuente** |
| 10_DB_6_4 | A1:P60 | Tabla 6.4 ancha (56 lat×mes) | 56 (solo claves) | Tabla14 | — | Dato fuente (huérfano) |
| 11_EXAMPLES_6_1_6_2 | A1:F41 | Ejemplos 6.1 y 6.2 (ES) | 25 | Tabla15, Tabla16 | — | Ejemplo + estado |
| 12_VALIDATION_6_2_6_4 | A1:H12 | 9 pruebas 6.2–6.4 | 0 | Tabla17 | — | Estado (tecleado) |
| 13_AUTO_WALL_ROOF | A1:M33 | Módulos techo y pared con PASS vivos | 45 | Tabla20, Tabla21 | 6 clásicas | Cálculo + prueba |
| 14_LISTS | A1:R94 | Listas de validación y estados | 0 | — | — | Listas |
| 15_DB_6_2_NORMALIZED | A1:F1345 | 1 344 filas largas (copia estática) | 0 | Tabla18 | — | **Dato (lo que usan las fórmulas)** |
| 16_DB_6_4_NORMALIZED | A1:F729 | 728 filas largas (copia estática) | 0 | Tabla19 | — | **Dato (lo que usan las fórmulas)** |
| 17_DASHBOARD | A1:H19 | KPI y resumen | 11 | — (1 gráfico) | — | Reporte |
| 18_EXAMPLES_6_3_6_17 | A1:G22 | Banco de ejemplos 6.3–6.17 | 13 | — | — | Prueba |
| 19_SOLAR_VISUAL | A1:H18 | Visor solar por hora | 28 | — | 4 x14 | Visual |
| 20_PENDING_DATA | A1:J19 | Cola de captura 6.5+ | 0 | — | — | Pendiente |

Total: **357 fórmulas** (356 visibles a `openpyxl` + 1 oculta bajo merge). Detalle celda por celda en `EXCEL_FORMULA_MAP_REV00.csv`.

### 2.2 Tablas estructuradas (21)

Tabla2 `01!F3:H9`, Tabla3 `01!A3:D16`, Tabla5 `02!A8:J19`, Tabla6 `02!A26:H33`, Tabla7 `02!A37:H48`, Tabla4 `04!A7:M43`, Tabla1 `04!A47:D911`, Tabla11 `05!A4:AF60`, Tabla8 `06!A3:H9`, Tabla9 `07!A3:G14`, Tabla12 `08!A5:B8`, Tabla10 `08!A18:H23`, Tabla13 `09!A4:K61`, Tabla14 `10!A4:P60`, Tabla15 `11!A5:F16`, Tabla16 `11!A20:F38`, Tabla17 `12!A3:H12`, Tabla20 `13!A24:D30`, Tabla21 `13!J25:M33`, Tabla18 `15!A1:F1345`, Tabla19 `16!A1:F729`.

Observación: **ninguna fórmula usa referencias estructuradas.** Todos los lookups usan rangos fijos (`'04_DB_6_1'!$A$8:$M$43`, `$C$48:$C$911`, `'09_DB_6_3'!$A$5:$K$61`, `'15_…'!$2:$1345`, `'16_…'!$2:$729`). Agregar filas a una tabla no extiende los lookups.

### 2.3 Nombres definidos, vínculos externos, protección

- Nombres definidos: **ninguno** [XML].
- Vínculos externos: **ninguno** (no existe `externalLinks`; ninguna fórmula usa `[n]`) [XML].
- Protección de hoja: **ninguna de las 21 hojas** [XML]. No hay celdas desbloqueadas como zona de entrada: las celdas están "bloqueadas" por defecto pero sin protección, lo que no tiene efecto. Cualquier fórmula puede sobrescribirse; el manual pide "no escribir encima de las celdas verdes" pero el libro no lo impone.
- Hojas ocultas: ninguna. Hojas muy ocultas: ninguna.
- Fórmula oculta bajo merge: `08_STAGE1_6_1!D11:E11` (ver AUD-09).

### 2.4 Validaciones de datos

| Hoja | Rango | Origen de la lista |
|---|---|---|
| 01_PROJECT_INPUTS | `B34:B45` | `14_LISTS!$N$2:$N$13` (tipo de elemento) |
| 01_PROJECT_INPUTS | `C34:C45` | `14_LISTS!$O$2:$O$13` (módulo) |
| 01_PROJECT_INPUTS | `D34:D45` | `14_LISTS!$D$2:$D$9` (orientación) |
| 01_PROJECT_INPUTS | `E34:E45` | `14_LISTS!$R$2:$R$93` (clave de selección: techos 6.1 + construcciones 6.3) |
| 01_PROJECT_INPUTS | `G34:G45`, `B29` | `14_LISTS!$B$2:$B$25` (horas) |
| 01_PROJECT_INPUTS | `H34:H45`, `B28`, **`B26`** | `14_LISTS!$L$2:$L$13` (mes, inglés) |
| 01_PROJECT_INPUTS | `I34:I45`, `B27`, **`B25`** | `14_LISTS!$H$2:$H$9` (latitud 0–56) |
| 08_STAGE1_6_1 | `B6` | lista literal 1–24 |
| 13_AUTO_WALL_ROOF | `B4` / `K4` / `B5,K6` / `B7,K8` (mes en español) / `B8,K9` (latitud) / `K5` | listas literales |
| 19_SOLAR_VISUAL | `B4:B7` | `14_LISTS` (hora, orientación, latitud, mes) |

Las filas en negrita son validaciones desplazadas (AUD-11). La columna `F` (área), `J` (K), `K` (f) no tienen validación de rango ni de tipo.

### 2.5 Formato condicional

`01` (3 reglas sobre `S34`: provisional/verified/PENDING TABLE), `03` (5 estados, incluye "Verified with source exceptions", que **ninguna fila usa**), `04` (2), `06` (2), `08` (4), `19` (4). `01` no tiene regla para `needs_manual_confirmation`, así que una selección en revisión se ve igual que una sin marca.

### 2.6 Rangos de entrada

`01!B22:B30` y `I22:I30` (proyecto y condiciones), `01!B34:K45` y `Q34:Q45` (12 elementos), `08!B5:B8`, `13!B4:B12` y `K4:K13`, `19!B4:B7`, `11!B` (valores del ejemplo). La hoja `01` además conserva un **segundo bloque de entradas heredado** (filas 3–16, `Tabla2`/`Tabla3`) cuyos valores nunca alimentan una fórmula (AUD-13).

## 3. Clasificación de datos (punto 2)

| Categoría | Dónde está | Estado |
|---|---|---|
| **Datos fuente** | `04_DB_6_1` (A8:M43, A48:D911), `05_DB_6_2`, `09_DB_6_3`, `10_DB_6_4`, y sus copias largas `15`, `16` | `verified` / `provisional` / `needs_manual_confirmation` en texto libre; **sin referencia a evidencia por fila** |
| **Datos de ejemplo** | `01!B22:B24`, `B27:B29`, `I22:I29`, fila 34; `08!B5:B8`; `11` (todo); `13!B4:B12`, `K4:K13`; `18` (todo); `19!B4:B7` | Reproducen ejemplos del libro; no son datos de proyecto |
| **Entradas del usuario** | las celdas de la sección 2.6 | Sin protección ni validación de rango |
| **Resultados calculados** | `01!L34:S45`, `B48:B51`; `02!K30:M33`; `08!E5:E15`; `13!B13:B20`, `K14:K22`; `17!F4:F7` | Fórmulas |
| **Resultados tecleados (hardcoded)** | `01!Q34:Q45` (latente = 0); `04!B915:F917` (conteos); `05!AA5:AD60` (resúmenes); `12!C4:D12`; `17!B4`, `B8`; `18!D5`, `D6`, `D13`, `D19` | Ver AUD-07, 10, 13, 15 |
| **Estados de validación** | `03!F4:F23`; `06!E4:E9`; `08!G19:G23`; `11!E`; `12!F4:F12`; `13!D25:D30`, `M26:M33`; `14_LISTS!P`; `17!F11:F18`; `18!F4:F22` | Solo `13` calcula PASS/REVIEW con fórmula; el resto está **tecleado** |

## 4. Datos demostrativos, no de ACR Panamá (punto 3)

**Confirmado.** Washington D.C., 40 °N, julio, 14 h, 78 °F interior, 91 °F BS exterior y la fila de cubierta de 1 200 ft² son el **Ejemplo 6.1 de la edición en español** (libro p. 141, PDF p. 154) [FUENTE]:

| Dato | Libro ES, Ej. 6.1 | Maestro (`01`, fila 34) |
|---|---|---|
| Techo | 30 × 40 ft = 1 200 ft², concreto pesado 4 in + 1 in aislamiento + cielo raso (tipo 9) | `SC-09-P`, `F34 = 1200` |
| Hora y fecha | 2 PM solar, 21 de julio | `G34 = 14`, `H34 = July` |
| tR | 78 °F | `I22 = 78` |
| BS exterior / rango | 91 °F (Tabla A.9) / 18 °F | `I28 = 91`, `I26 = 18` |
| t0 | **83 °F** impreso | `I27 = 83` (tecleado) |
| DTCE, LM | 29, +1 | `L34 = 29`, `M34 = 1` |
| DTCEe | 28 °F | `N34 = 28` |
| U | 0,13 (redondeado) | `O34 = 0.128` (valor de tabla) |
| Q | 4 370 Btu/h | `P34 = 4 300,8` (−1,6 % por redondeo de U) |

Etiquetas en el libro que lo confirman: `B23 = "Washington, D.C."`, `B24 = "Local comercial de prueba"`, `K27 = "t0 / ejemplo"`, `K22 = "tR"`. En las hojas revisadas **no aparece ningún dato de ACR Panamá**.

Advertencias:
1. La edición en **inglés** usa otro caso (Ej. 6.1: tR 76 °F, to 95 °F, ta 86 °F, CLTDc 33 °F, Q ≈ 5 070 Btu/h). No debe validarse el maestro contra ese ejemplo con estas entradas.
2. El módulo `01` da 4 300,8 Btu/h (U = 0,128) mientras `11`/`13` dan 4 368 (U redondeada a 0,13). Ambos son "demo", pero el formulario (`02!K30:M31`) y el dashboard (`17!F4:F7`) los muestran como "Room/building cooling load" sin marca "EJEMPLO" (AUD-17).

## 5. Trazabilidad Tablas 6.1–6.4 ↔ índice canónico (punto 4)

| ID canónico | ES / EN | Hoja de datos | Estado en `03` | Estado real observado | Evidencia |
|---|---|---|---|---|---|
| `roof_cltd` | 6.1 / 6.1 | `04_DB_6_1` | **READY** | **No es READY**: 3 selecciones `needs_manual_confirmation` (NC-04-P/A, SC-08-P) + 3 selecciones con datos corridos marcadas `verified` (SC-04-A, SC-05-P, SC-06-P) + 1 dato horario erróneo (NC-05-P h17) | AUD-01, 06, 08 |
| `wall_cltd` | 6.2 / 6.2 | `05` (huérfana) → `15` | PROVISIONAL | 6 de 56 filas con resumen incoherente con sus propias 24 horas; sin contraste con fuente | AUD-10 |
| `wall_construction` | 6.3 / 6.3 | `09_DB_6_3` | PROVISIONAL | Integridad interna correcta (57 IDs únicos, grupos A–G); sin contraste con fuente salvo WB03-19 | — |
| `cltd_correction` | 6.4 / 6.4 | `10` (huérfana) → `16` | PROVISIONAL | Banda 8 °N correcta; **7 filas con diferencias respecto a la fuente + 1 fila con latitud mal etiquetada + 56 °N solo respaldada por la edición ES** | AUD-02, 03, 16 |

Otros hallazgos de trazabilidad:

- **El índice no se deriva de los datos.** `03!F4:F23` son textos tecleados; `17!B5:B14` los cuentan con `COUNTIF`, así que el dashboard repite la etiqueta READY sin evidencia.
- **Contradicción de estados.** `14_LISTS!P2:P3` marca `Roof 6.1/6.4` y `Wall 6.2-6.4` como `READY` ("deterministic"), mientras `03!F5:F7` dice PROVISIONAL.
- **Las páginas citadas son de extractos**, no de los PDF entregados (`ES p.7 / libro 137`, `EN pp.7–8 / libro 124–125`). Equivalencias en el Anexo A.
- **Dos tablas EN sin ID canónico.** El índice mapea EN 6.1–6.8 y 6.11–6.22; **faltan EN 6.9 y 6.10** (el `README` declara 6.1–6.22). La fila `glass_clf_no_shading` queda en `RECONCILE` pero no enumera esas dos tablas. No se confirmó su contenido en la fuente.
- **Tabla 6.4 con dos orígenes distintos.** EN cita *1989 ASHRAE Handbook—Fundamentals* y cubre 0–48 °N; ES cita *1979 ASHRAE Load Calculations Manual* y cubre 0–56 °N. El índice declara `ES+EN` para las dos.
- **La Tabla 6.4 del maestro es idéntica, celda por celda, a la del Excel de Alejandro Pinto** (56/56 filas, 0 diferencias), incluidos sus errores. El maestro afirma haber corregido de Alejandro solo cuatro puntos (NC-08-P h9 y U, NC-04-P, SC-08-P) y no detectó estos.
- **El corrimiento de AUD-01 también nace en el Excel de Alejandro**: sus filas 29–31 (techos con cielo raso 5–7) tienen los datos del techo 5 sin etiqueta y las etiquetas "techo 5/6" sobre los datos de los techos 6/7. El maestro heredó la desalineación.

## 6. Verificación de lookups (punto 5)

| Lookup | Fórmula (en `01`, fila 34) | Resultado demo | Estado de la prueba |
|---|---|---|---|
| **Selección** (techo / construcción) | `VLOOKUP(E34,'04_DB_6_1'!$A$8:$M$43,8,FALSE)` / `VLOOKUP(E34,'09_DB_6_3'!$A$5:$K$61,9,FALSE)` | U = 0,128 | Columnas 8 (U) y 9 (estado) correctas contra la cabecera. Falla de datos en 3 selecciones (AUD-01). |
| **Hora** | `SUMIFS('04_DB_6_1'!$C$48:$C$911,…$A$48:$A$911,E34,…$B$48:$B$911,G34)` | CLTD = 29 (coincide con fuente ES y EN) | **Cero silencioso** si el par no existe [RECALC] (AUD-04). |
| **Orientación** | `D34` como criterio de `15_…!$B` (paredes) y de `16_…!$C` (LM) | No ejercitado en la demo (techo) | Las 8 orientaciones existen en `16` (NE y NW, E y W, SE y SW duplican la columna combinada de la fuente: simétricas en las 56 filas). Sin prueba de fuente para paredes. |
| **Grupo constructivo** | `VLOOKUP(E34,'09_DB_6_3'!$A$5:$K$61,5,FALSE)` → clave de `15` | No ejercitado en `01`; sí en `11!C21`/`13!K14` (WB03-19 → E) | Correcto para WB03-19. |
| **Mes** | `VLOOKUP(H34,'14_LISTS'!$L$2:$M$13,2,FALSE)` (inglés) / `$E:$F` en `13` (español) | July → `May/Jul` | Dos vocabularios de mes entre hojas; ambos mapean igual. |
| **Latitud** | `I34` contra `16!$A` | 40 → LM = 1 | Lista cerrada 0,8,…,56 (sin interpolación). **Fallo en 8/Jun y 16/Jun** (AUD-02). |

## 7. Ecuación de corrección CLTD/DTCEe y constantes 78/85 (punto 6)

**Fórmula del libro** (`01!N34`): `=IF(OR(L34="",M34=""),"",((L34+M34)*J34+(78-$I$22)+($I$27-85))*K34)`

**Fuente ES, Ec. 6.2 (libro p. 141)** [FUENTE]: `DTCEe = ([DTCE + LM] × K + [78 − tR] + [t0 − 85]) × f`. **La fórmula coincide.** El `MANUAL` (línea de la ecuación) y `07!E28` también la describen así.

**Fuente EN, Ec. 6.2 (libro p. 123)** [FUENTE]: `CLTDc = CLTD + LM + (78 − tR) + (ta − 85)` — **sin K ni f.** Con K = f = 1 ambas dan lo mismo.

**Qué son 78 y 85 según la fuente.** Las Tablas 6.1 y 6.2 se calcularon bajo cuatro condiciones base (EN p. 123): (1) temperatura interior **78 °F** BS, (2) temperatura exterior promedio del día de diseño **85 °F** BS, (3) 21 de julio, (4) 40 °N. Los términos `(78 − tR)` y `(t0 − 85)` re-basan el CLTD cuando el proyecto difiere de esas condiciones. Son **constantes de la tabla, no entradas del proyecto**: no deben eliminarse ni sustituirse por `tR` o `t0` (el `07!G28` lo advierte: "No sustituir 78 por t0").

**Signos.** Correctos: un recinto más frío que 78 °F suma (EN Ej. 6.1: tR = 76 → +2); una temperatura media exterior menor que 85 °F resta (ES Ej. 6.1: t0 = 83 → −2).

**t0.** Eq. 6.3 (EN p. 123): `ta = to − DR/2`. El maestro **teclea** `I27 = 83` en vez de calcularlo (AUD-05). Hay que conservarlo solo como caso de reproducción del ejemplo impreso.

**Constantes en fórmula.** `78` y `85` están escritos literalmente en las 12 filas de `01!N` y en `11!D13`, `13!B17`, `13!K19`. Recomendación (plan §3): moverlos a celdas nombradas con cita (`TR_BASE_TABLAS = 78`, `TA_BASE_TABLAS = 85`), no eliminarlos.

**f solo aplica a techos** (ES, p. 141: "sólo para el techo"), pero `N34:N45` multiplica por `K{n}` (f) también en filas de pared, sin restricción (AUD-14).

## 8. Observaciones (punto 7)

Formato de cada observación: ubicación, dato o fórmula actual, resultado, criterio esperado o fuente, impacto, prueba de corrección. Las filas de `10_DB_6_4`, `04_DB_6_1` y `16_DB_6_4_NORMALIZED` son números de fila de esas hojas.

### AUD-01 — Crítico — Techos con cielo raso corridos una fila (`04_DB_6_1`) [XML][FUENTE]

- **Ubicación:** metadatos `A31:M34` (SC-04-A, SC-05-P, SC-06-P, SC-07-P); horarios `A600:D695` (SC-04-A en 600–623, SC-05-P en 624–647, SC-06-P en 648–671, SC-07-P en 672–695).
- **Dato actual vs fuente** (Tabla 6.1 con cielo raso, EN libro p. 125 / PDF 143):

| Selección | Maestro: peso, U, h1–h8, máx/mín/dif | Fuente: lo que le corresponde |
|---|---|---|
| SC-04-A | 10 lb/ft², 0,083; horario = copia de SC-04-P | El techo 4 **no tiene alterno** en la fuente (30 lb/ft², 0,131). El 10 / 0,083 es del techo 5. |
| SC-05-P ("madera 1 in + 2 in aislamiento") | 26, 0,109; 32 28 23 19 16 13 10 8; 54 / 7 / 47 | Techo 5: **10 lb/ft², 0,083; 25 20 16 13 10 7 5 5**; hora máx 18; mín 5; máx 57; dif 52. Lo que tiene el maestro es el techo 6. |
| SC-06-P ("concreto liviano 6 in") | 15, 0,096; 34 31 29 26 23 21 18 16; 44 / 15 / 29 | Techo 6: 26 lb/ft², 0,109; máx 54. Lo que tiene el maestro es el techo 7. |
| SC-07-P | 15, 0,096; idéntico a SC-06-P (24/24 horas) | Techo 7: 15, 0,096 (correcto, pero duplicado). |

  El horario real del techo 5 (con cielo raso) **no existe en el libro**.
- **Resultado [RECALC]:** fila de prueba `SC-05-P`, 18 h, 1 200 ft², lat 40, julio: `L = 52`, `O = 0.109`, `P = 6 670,8 Btu/h`, estado `verified`.
- **Esperado:** CLTD 57 y U 0,083 → DTCEe = (57+1)·1 + 0 + (83−85) = 56 → **5 577,6 Btu/h**. El maestro sobrestima 19,6 %. A 15 h el CLTD es 36 vs 48 de la fuente.
- **Origen:** el Excel de Alejandro (hoja `6.1`, filas 29–31) tiene los datos del techo 5 sin etiqueta y las etiquetas 5 y 6 sobre los datos de 6 y 7; la carga del maestro leyó etiqueta primero.
- **Impacto:** cualquier proyecto con cubierta madera 1 in + 2 in aislamiento y cielo raso, o concreto liviano 6 in con cielo raso, calcula con datos de otra construcción, marcado `verified`.
- **Prueba de corrección:** (1) completar y reasignar desde la página 125; (2) para las 26 selecciones primarias, `MIN`, `MAX`, `MAX−MIN` y hora de máx recalculados desde las 24 horas deben coincidir con el resumen impreso (excepto NC-04, ver abajo); (3) ningún par de selecciones primarias puede tener los 24 valores idénticos; (4) `SC-05-P`, 18 h → CLTD 57, U 0,083.

### AUD-02 — Crítico — Latitud mal etiquetada en `10_DB_6_4!A18` (clave duplicada y clave faltante) [XML][RECALC][FUENTE]

- **Ubicación:** `10_DB_6_4!A18` dice `16` y debe decir `8`; propagado a `16_DB_6_4_NORMALIZED!A171:A183` (13 filas). La banda 16 °N / Jun queda en `10!18` y `10!25` (en `16`, filas 171–183 y 262–274).
- **Evidencia:** la fila 18 cierra el bloque de 7 meses de la banda 8 °N (filas 12–18) y sus 13 valores (`9, 6, 4, 4, 0, −2, −2, −6, −8, −8, −9, −7, −2`) coinciden con la fila "Jun" de 8 °N de la Tabla 6.4 (EN p. 128) [FUENTE].
- **Resultado [RECALC]** (SC-09-P, 14 h, 1 200 ft², junio): lat 8 → `M = 0` (clave inexistente, sin error), Q = 4 147,2; lat 16 → `M = −2` (suma de −2 de la fila 18 y 0 de la fila 25), Q = 3 840.
- **Esperado:** lat 8/Jun HORA = −2 → Q = 3 840 (el maestro da +8,0 %); lat 16/Jun HORA = 0 (fila 25; confirmar contra fuente) → Q = 4 147,2 (el maestro da −7,4 %).
- **Impacto:** el SUMIFS suma filas duplicadas (doble conteo) y devuelve 0 si falta la clave. Banda 8 °N, junio: la banda más cercana a Panamá queda sin dato.
- **Prueba de corrección:** `COUNTIFS(lat, mes, superficie)=1` para las 728 claves; existen 56 combinaciones lat×mes × 13 superficies; `SUMIFS(8, Jun, HORA)=−2`; `SUMIFS(16, Jun, HORA)=0`.

### AUD-03 — Crítico — Valores de la Tabla 6.4 distintos de la fuente (heredados del Excel de Alejandro) [FUENTE][LECTURA]

Comparación de 42 de las 56 filas (lat 0, 8, 16 contra EN a 170 dpi; lat 40, 48, 56 contra ES a 120 dpi y EN); **no se compararon lat 24 y 32**.

| Fila `10` | Lat / mes | Columna | Maestro | Fuente | Δ °F |
|---|---|---|---|---|---|
| 8 | 0 / Mar/Sept | HORA | −1 | 0 | −1 |
| 9 | 0 / Abr/Ago | **N** | **−5** | **+5** | **−10** (signo) |
| 21 | 16 / Feb/Oct | ESE/WSW; SE/SW; SSE/SSW; S | −1; 4; 9; 13 | 0; 2; 5; 7 | +1 a +6 (copia de la fila Dic) |
| 23 | 16 / Abr/Ago | ESE/WSW | −1 | −3 | +2 |
| 41 | 40 / Ene/Nov | N; NNE/NNW; NE/NW | −6; −8; −11 | −5; −7; −10 | −1 |
| 44 | 40 / Abr/Ago | SE/SW; SSE/SSW; S; **HORA** | 0; 0; 1; **1** | 2; 3; 4; **−3** | hasta **+4** |
| 50 | 48 / Mar/Sept | N | −5 | −4 | −1 (baja confianza) |

La Tabla 6.4 del maestro es **idéntica (56/56 filas)** a la del Excel de Alejandro; los errores son suyos y no se detectaron. En `16` están, por ejemplo, en las filas 53 (0/Mar-Sept/HORA = −1), 54 (0/Abr-Ago/N = −5), 221 (16/Feb-Oct/S = 13), 243 (16/Abr-Ago/ESE-WSW = −1), 470 (40/Ene-Nov/N = −6) y 521 (40/Abr-Ago/HORA = 1).

- **Impacto:** error de LM de hasta 10 °F en pared norte a 0 °N en abril/agosto y de 4 °F en techos a 40 °N en abril/agosto. La demostración usa 40 °N / May-Jul / HORA (= 1) y 40 °N / Jun / S (= −1), que sí coinciden, por eso las pruebas PASS no lo ven. La banda 8 °N (filas 12–17) coincide con la fuente.
- **Prueba de corrección:** segunda transcripción independiente de las 56 filas y diff automático contra `10`; confirmar con la copia del profesor las celdas de baja confianza.

### AUD-04 — Alto — Cero silencioso en los lookups (`01!L34:M45`, `13!B14,B16,K16,K17`) [RECALC]

- **Fórmula actual (`01!L34`, rama techo):** `IFERROR(SUMIFS('04_DB_6_1'!$C$48:$C$911,…,E34,…,G34),"")`. `SUMIFS` devuelve 0 cuando no encuentra, no un error; `IFERROR` nunca se activa y la guarda `OR(L34="",M34="")` de `N34` tampoco.
- **Resultados [RECALC]** (copia de trabajo, ver Anexo C): hora vacía → `L = 0`, `N = −1`, `P = −153,6 Btu/h` (carga **negativa**), estado `verified`; `B48` suma ese valor. Selección inexistente → `L = 0`, `N = −1`, pero `O` vacío evita `P` (solo ese caso queda parcialmente protegido, por `S = "NOT FOUND"`).
- **Esperado:** `=IF(COUNTIFS(claves…)=1, SUMIFS(…), "")` y un estado `KEY_NOT_FOUND` / `KEY_DUPLICATED`; ninguna carga negativa; `B48:B51` excluye filas incompletas.
- **Prueba de corrección:** reproducir los 4 escenarios del Anexo C: todos deben dar `""` en `L`, `M`, `N`, `P` y un estado explícito.

### AUD-05 — Alto — t0 tecleado y no calculado (`01!I27`, `13!B11`, `K12`, `11!B11`) [FUENTE][XML]

- **Actual:** `I27 = 83` (texto "Average outdoor DB"). `I28 − I26/2 = 91 − 9 = 82`.
- **Fuente:** Ec. 6.3 (EN p. 123): `ta = to − DR/2`. La línea impresa del Ej. 6.1 (ES p. 141) da 83 °F, que no sigue de su propia expresión; en el escaneo hay una anotación manuscrita `t0 = 91 − 18/2 = 82 °F`. El maestro lo sabe: lo documenta como decisión (`07!E27`, `07!G35`: "examples preserve published t0") y marca `REVIEW` en `11!E11` ("su aritmética impresa es inconsistente"). La decisión es razonable para reproducir el ejemplo; lo que falta es que el cálculo normal no dependa de ese valor tecleado.
- **Impacto:** con t0 = 82, DTCEe = 27 y Q = 4 147,2 Btu/h (−3,6 % frente a 4 300,8). Peor: un usuario que cambie `I28` o `I26` no verá cambiar `I27`, y `N` usará un t0 inconsistente.
- **Corrección:** `I27 = I28 − I26/2`; conservar 83 solo como caso de prueba "ES Ej. 6.1 (valor impreso)", con DTCEe esperado 28 y Q 4 370 (U = 0,13).
- **Prueba:** cambiar `I28` de 91 a 95 → `I27` = 86 y `N34` = 31; con 91/18 → DTCEe 27.

### AUD-06 — Alto — READY y `verified` sin evidencia [XML][FUENTE]

| Lugar | Estado | Problema |
|---|---|---|
| `03_TABLE_INDEX!F4` | `roof_cltd` = READY | Ver AUD-01, 03, 08 y las 3 selecciones `needs_manual_confirmation` |
| `14_LISTS!P2:P3` | `Roof 6.1/6.4` y `Wall 6.2-6.4` = READY | Contradice `03!F5:F7` (PROVISIONAL) |
| `04_DB_6_1` col. `I` (33 selecciones) y `D` (791 filas) | `verified` | 3 de las 33 tienen datos corridos y 1 fila horaria difiere de la fuente |
| `18_EXAMPLES_6_3_6_17!F4:F19` | READY en **16 filas** | Ninguna usa un dataset de tabla 6.5+ (pendientes): son aritmética de constantes o valores tecleados (`D5 = 218`, `D6 = 0.64`, `D13 = 8300`, `D19 = 3000`; `D16` vacío) |
| `17_DASHBOARD!B8` | "11 passed" | Texto tecleado; la suite Python no está en el libro ni fue entregada |

`READY` tiene tres significados distintos en el libro (índice de tablas, lista de módulos, banco de ejemplos). El manual pide "comparar Excel/Python → marcar READY"; ese paso no deja rastro.

- **Esperado:** `READY` solo si existe, por fila, referencia de evidencia (página, fecha, revisor) y la verificación independiente cubre el 100 % del dataset de esa tabla. Para 6.1 el estado que describe la realidad es el que ya define el formato condicional de `03`: "Verified with source exceptions".
- **Prueba:** `COUNTIFS(estado,"READY",evidencia,"")` = 0.

### AUD-07 — Alto — Estados PASS tecleados (`06!E4:E9`, `08!G19:G23`, `11!E`, `12!C4:F12`) [XML]

- `06_VALIDATION`: `D` tiene 6 fórmulas, pero `E` (PASS/REVIEW) y `C` (esperado) son texto; **nada compara C con D**. `D7 = 0.134*100*20` no referencia ninguna celda (prueba que 0,134×100×20 = 268).
- `08_STAGE1_6_1!G19:G23`: PASS/REVIEW tecleado.
- `11`: la columna `E` es texto; `C7`, `C9`, `C10`, `C12`, `C15` repiten la entrada tecleada.
- `12_VALIDATION_6_2_6_4`: **0 fórmulas**; `D` ("Observed") y `F` son texto: las 9 pruebas dicen PASS sin leer el libro.
- Contraste: `13_AUTO_WALL_ROOF!D25:D30` y `M26:M33` **sí** calculan `IF(…,"PASS","REVIEW")` con fórmulas vivas. Ese es el patrón correcto.
- **Esperado:** `Status = IF(ABS(Observed−Expected)<=Tolerance,"PASS","FAIL")` con `Observed` enlazado a la celda real.
- **Prueba:** alterar un dato (p. ej. `04!C…` de NC-01-P h14) y verificar que el estado cambia a FAIL.

### AUD-08 — Medio — NC-05-P, hora 17 (`04_DB_6_1!C208`) [FUENTE]

- **Actual:** 61, estado `verified`. **Fuente** (EN p. 124, techo 5 sin cielo raso, horas 14–24: 57 63 64 62 57 48 37 26 18 11 7): **62**. Verificado con ampliación.
- **Impacto:** −1 °F de CLTD (−1,6 %) en esa hora.
- **Prueba:** comparar las 24 horas de NC-05-P con la fuente.

### AUD-09 — Medio — Fórmula oculta bajo celda combinada (`08_STAGE1_6_1!D11:E11`) [XML][RECALC]

- **Actual:** merge `A11:H11` con el texto de la nota en `A11`; `D11` ("Table 6.1 CLTD (°F)") y `E11` (`=IF(OR($B$5="",$B$6=""),"",SUMIFS('04_DB_6_1'!$C$48:$C$911,…))`, resultado 79) quedan **ocultas**. `E12` y `E13` dependen de `E11`.
- **Resultado [RECALC]:** al re-guardar el libro con `openpyxl` (que descarta las celdas no ancla de un merge) y recalcular, `E11` desaparece y `08!E13 = #VALUE!`.
- **Esperado:** la fila del lookup visible, sin merge sobre ella.
- **Prueba:** desombinar `A11:H11` en una copia; `E11` = 79 visible; mover la nota a otra fila.

### AUD-10 — Medio — Resúmenes de `05_DB_6_2` incoherentes con sus propias 24 horas [XML]

Resúmenes `AA:AD` recalculados desde las columnas horarias `C:Z`:

| Fila `05` | Grupo / orientación | Campo | Maestro | Recalculado |
|---|---|---|---|---|
| 5 | A / N | Diferencia | **−4** | 4 (signo) |
| 20 | B / NW | Diferencia | 9 | 12 |
| 31 | D / E | Diferencia | 23 | 25 |
| 37 | E / N | Máx; Dif | 22; 19 | 23; 20 |
| 45 | F / N | Máx | 23 | 24 |
| 50 | F / SW | Diferencia | 48 | 51 |

Estas columnas no alimentan fórmulas, pero indican un error en el dato horario o en el resumen que no se ha resuelto (55 de 56 filas siguen `provisional`; `15` coincide con `05`, así que el error está en ambas). **Prueba:** `=MAX(C5:Z5)−MIN(C5:Z5)` debe igualar `AC−AB` y `AD`; contrastar las 6 filas con la Tabla 6.2 (EN p. 126, ES p. 138).

### AUD-11 — Medio — Validaciones desplazadas en `01_PROJECT_INPUTS` [XML]

`B25` (nombre del ingeniero) tiene la lista de **latitud** y `B26` (profesor) la lista de **mes**; las celdas correctas son `B27` y `B28`. Quedan de filas insertadas. Si se edita el nombre, Excel rechaza todo valor que no sea una latitud o un mes. **Prueba:** ninguna validación de lista sobre celdas de texto libre.

### AUD-12 — Medio — `02_COMMERCIAL_FORM` es un esqueleto con errores de etiqueta [XML]

- `E4 = '01_PROJECT_INPUTS'!$I$22` (Indoor DB = 78) está bajo la etiqueta `D4 = "WB"`.
- `B5 = '01_PROJECT_INPUTS'!$I$30` (W exterior, vacía) muestra 0 en lugar de vacío.
- `K30:M31` apuntan a las mismas celdas `B48:B50` dos veces; `K32:M32` dicen `PENDING`.
- Conducción (`A8:J19`), solar (`A26:H33`) y cargas internas (`A37:H48`) no tienen fórmulas; `F49` y `G49` suman celdas vacías (0).
- **Prueba:** cada etiqueta debe coincidir con la variable enlazada; las celdas de entrada vacías deben mostrarse vacías.

### AUD-13 — Bajo — Defectos de diseño que degradan la confiabilidad

1. **Copias estáticas sin enlace.** `15` y `16` son valores pegados; las fórmulas leen `15`/`16`, nada lee `05`/`10` (0 referencias en 357 fórmulas). Corregir `05` o `10` no cambia ningún resultado.
2. **Doble zona de entrada** en `01`: filas 3–16 (`Tabla2`/`Tabla3`) nunca se leen.
3. **Constantes literales** 78 y 85 en las fórmulas.
4. **`Q34:Q45`** (latente) tecleado en 0; `R35:R45` muestra 0 en filas vacías porque `AND(P="",Q="")` es falso.
5. **Tope de 12 filas:** `B48:B50` suman `P34:P45`; fila 46–47 son títulos.
6. **Rangos fijos** (sección 2.2).
7. **Sin protección** de hoja (sección 2.3).
8. **Estado horario en texto libre** (5 variantes en `04!D48:D911`) y sin regla de formato para `needs_manual_confirmation`.

### AUD-14 — Medio — K y f respecto de la fuente (`01!N34:N45`) [FUENTE]

La EN no tiene K ni f; la ES sí (K = 1,0 recomendado donde los colores se oscurecen; **f = 0,75 solo para techos con ventiladores de entrepiso**, 1,0 en los demás casos). `N` multiplica por `K{n}` (f) en filas de pared. **Esperado:** `IF(C="Roof 6.1/6.4", f, 1)`; rango de validación 0,75–1,0; nota de fuente por edición. **Prueba:** una fila de pared con f = 0,75 debe seguir calculando con f = 1.

### AUD-15 — Bajo — `18_EXAMPLES_6_3_6_17!C4:C22` guardado como texto [XML]

Los valores publicados (`'1620'`, `'218'`, `'5960 @ 8 AM'`) son texto: ninguna fórmula puede compararlos numéricamente (`#VALUE!`). **Prueba:** columna numérica separada de la nota.

### AUD-16 — Medio — Índice incompleto y fuentes mezcladas [XML][FUENTE]

EN 6.9 y 6.10 sin ID canónico; tablas de apéndice (A.6 de latitud y A.9 de condiciones de diseño) usadas por los ejemplos ES sin entrada en `03`/`20`; Tabla 6.4 con dos orígenes (sección 5). **Prueba:** cada tabla de ambas ediciones tiene exactamente un ID canónico y una página PDF real de los libros entregados.

### AUD-17 — Medio — La demostración aparece como resultado vigente [XML]

`02!K30:M31` y `17!F4:F7` muestran 4 300,8 Btu/h y 0,3584 TR sin la marca "EJEMPLO". En una copia de proyecto estos números quedarían junto al nombre del edificio. **Prueba:** tras limpiar la copia de trabajo, `01!B48:B51` debe estar vacío y el dashboard no puede mostrar cifras.

## 9. Pruebas de ejemplo PASS frente a verificación completa del dataset (punto 8)

| Tabla | Valores del dataset | Valores que ejercitan las pruebas PASS del libro | Cobertura PASS | Verificación independiente de esta auditoría |
|---|---|---|---|---|
| 6.1 CLTD techos | 864 (36 selecciones × 24 h) | 6: SC-09-P@14, NC-01-P@14, SC-01-P@15, NC-08-P@9; NC-04-P y SC-08-P quedan en REVIEW | **0,7 %** | 338 valores horarios (39 %) de las selecciones primarias + resumen impreso de las 26 primarias → 36 diferencias (35 en SC-05/SC-06, 1 en NC-05-P). Alternos: 9 comparados, horario idéntico al primario. |
| 6.2 CLTD paredes | 1 344 | 1 (E / S / 16 h = 32) | **0,07 %** | Solo consistencia interna: 6 filas con resumen incoherente. Sin contraste de fuente. |
| 6.3 construcción | 57 filas | 1 (WB03-19, U = 0,319) | 1,8 % | Estructural (IDs únicos y alineados). Sin contraste de fuente. |
| 6.4 corrección LM | 728 (56 × 13) | 2 (40 / May-Jul / HORA; 40 / Jun / S) | **0,3 %** | 42 de 56 filas comparadas → 6 filas con diferencias + 1 mal etiquetada + 1 de baja confianza. |

Por eso los 6+5+29+9+14 estados PASS de las hojas `06`, `08`, `11`, `12` y `13` conviven con AUD-01 a AUD-03: los ejemplos solo recorren celdas que sí están bien. Una prueba PASS de ejemplo **reproduce un caso del libro**; no certifica el dataset. Para declarar una tabla READY hace falta una comparación del 100 % de sus valores contra la fuente, con diff automático y huella de evidencia por fila.

## 10. Componentes que el libro aún no cubre (punto 9)

| Componente | Tabla / relación de la fuente | Estado en el libro | Qué hay hoy |
|---|---|---|---|
| Conducción por vidrio | Tabla 6.5 (CLTD vidrio), `Q = U·A·CLTDc` | PENDING (`03`, `20`) | Ejemplo tecleado en `18!D4` |
| Ganancia solar por vidrio | 6.6 SHGF, 6.7 SC, 6.8 CLF, sombreado 6.9 (ES) / 6.11 (EN) | PENDING | `18!D5 = 218`, `D6 = 0.64` tecleados |
| Personas | 6.11 ganancia, 6.12 CLF | PENDING | `18!D11:D12` aritmética de constantes |
| Alumbrado | `Q = 3,41·W·BF·CLF` (sin tabla propia) | Sin módulo | `18!D10` |
| Equipos y motores | 6.13, 6.14 | PENDING | `18!D13` tecleado, `D14` aritmética |
| Ventilación | 6.15 tasas, 6.16 reducción de BS | PENDING | `18!D17:D18` aritmética |
| Infiltración | 6.20 (ES) / 6.22 (EN), "aplicabilidad comercial por verificar" | PENDING | Ninguna |
| Particiones, pisos y techos interiores | Ec. 3.5, `Q = U·A·TD` (EN p. 130) | **No figura en el índice** | Ninguna |
| Condiciones de diseño y latitud | Tablas A.6 y A.9 (apéndice) | **No figuran en el índice**; `design_conditions` (6.10/6.12) PENDING | Entradas tecleadas del ejemplo |
| Ganancias de ducto, ventilador, bomba, fugas, retorno | Procedimiento del formulario | Filas del formulario sin fórmulas | `18!D19 = 3000` tecleado |
| Serpentín / refrigeración, carga latente | Psicrometría | Sin módulo | `01!B49` (latente) = 0 fijo |
| Pico horario y agregación | Selección de la hora pico | "Falta reconstruir" (`18!G22`) | Ninguna |
| Tablas residenciales (DTE, GLF, ZLF) | 6.17–6.19 ES | PENDING, fuera de alcance comercial | — |

Hoy el libro solo calcula **conducción por techo y pared**. Todo lo demás es ejemplo.

## 11. Copia `SECOND_FLOOR_WORKING` (punto 10)

Propuesta completa en `PROJECT_WORKBOOK_IMPLEMENTATION_PLAN_REV00.md`. Resumen:

1. El maestro permanece intacto (solo lectura, hash registrado).
2. No derivar la copia de trabajo del maestro actual: primero se crea una copia `…_MASTER_REV01_CANDIDATE.xlsx` donde se corrigen AUD-01 a AUD-07 con las pruebas de esta auditoría; `SECOND_FLOOR_WORKING` se deriva de esa candidata.
3. En la copia de trabajo se borran todos los valores del ejemplo (`01!B22:B29`, `I22:I30`, fila 34, `B35:K45`), se bloquean las fórmulas y se agrega una hoja de inventario con evidencia por fila.
4. **No se calcula la carga del segundo piso hasta contar con un inventario real de entradas** (áreas netas, orientaciones, construcciones, condiciones de diseño y latitud con fuente verificada).

## Anexo A — Mapa de páginas de las fuentes

| Contenido | EN: libro / PDF (PDF = libro + 18) | ES: libro / PDF (PDF = libro + 13) |
|---|---|---|
| Ecuaciones 6.1–6.3, condiciones base 78 °F / 85 °F / 21 julio / 40 °N | p. 123 / PDF 141 | p. 141 / PDF 154 (Ec. 6.2 con K y f) |
| Tabla 6.1 (techos) | pp. 124–125 / PDF 142–143 | p. 137 / PDF 150 |
| Tabla 6.2 (paredes) | p. 126 / PDF 144 | p. 138 / PDF 151 |
| Tabla 6.3 (grupos de pared) | p. 127 / PDF 145 | p. 139 / PDF 152 |
| Tabla 6.4 (LM) — EN: 1989 ASHRAE Handbook, 0–48 °N; ES: 1979 ASHRAE Load Calculations Manual, 0–56 °N | p. 128 / PDF 146 | p. 140 / PDF 153 |
| Ejemplo 6.1 y 6.2 | pp. 123 y 129 / PDF 141 y 147 | p. 141 / PDF 154 |
| Particiones (Ec. 3.5) | p. 130 / PDF 148 | — |

Ejemplo 6.1 EN: tR 76 °F, to 95 °F, DR 18 °F, ta 86 °F, CLTD 29, LM 1, CLTDc 33 °F, U 0,128, Q ≈ 5 070 Btu/h. Ejemplo 6.1 ES: tR 78 °F, to 91 °F, DR 18 °F, t0 83 °F (impreso), DTCEe 28 °F, U 0,13, Q 4 370 Btu/h.

## Anexo B — Valores de fuente transcritos para las correcciones

Tabla 6.1 con cielo raso (EN p. 125), solo lo leído con claridad:

| Techo | Peso | U | Horas 1–8 | Horas 15–24 | Hora máx / mín / máx / dif |
|---|---|---|---|---|---|
| 5 | 10 | 0,083 | 25 20 16 13 10 7 5 5 | 48 53 57 57 56 52 46 40 34 29 | 18 / 5 / 57 / 52 |
| 6 | 26 | 0,109 | 32 28 23 19 16 13 10 8 | 36 42 48 52 54 54 54 47 42 37 | 20 / 7 / 54 / 47 |
| 7 | 15 | 0,096 | 34 31 29 26 23 21 18 16 (ver maestro SC-07-P) | 30 34 38 41 43 44 44 42 40 37 | 21 / 15 / 44 / 29 |

Las horas 9–14 del techo 5 con cielo raso **no se transcribieron** y deben leerse en la página 125.

## Anexo C — Escenarios de recálculo (copia de trabajo, el maestro no se tocó)

Archivo: `scratch/test_silent_zero.xlsx` (no incluido; se regenera con el procedimiento del Anexo D). Filas de `01_PROJECT_INPUTS` rellenadas con `C = "Roof 6.1/6.4"`, `E = "SC-09-P"`, `F = 1200`, `G = 14`, `H = July`, `I = 40`, salvo lo indicado:

| Fila | Cambio | L (CLTD) | M (LM) | N | O (U) | P (Q) | S |
|---|---|---|---|---|---|---|---|
| 34 | base | 29 | 1 | 28 | 0,128 | 4 300,8 | verified |
| 35 | `H = June`, `I = 8` | 29 | **0** | 27 | 0,128 | 4 147,2 | verified |
| 36 | `H = June`, `I = 16` | 29 | **−2** | 25 | 0,128 | 3 840 | verified |
| 37 | `G` vacío | **0** | 1 | −1 | 0,128 | **−153,6** | verified |
| 38 | `E = NOPE-01` | 0 | 1 | −1 | vacío | vacío | NOT FOUND |
| 39 | `E = SC-05-P`, `G = 18` | 52 | 1 | 51 | 0,109 | 6 670,8 | verified |

`B48` (suma sensible) = 18 805,2. Además `08!E13 = #VALUE!` tras re-guardar (AUD-09).

## Anexo D — Reproducción y verificación de entrega

1. Hash del maestro: `sha256sum Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` → debe dar el valor de la cabecera.
2. Inventario y fórmulas: leer el XML (`xl/worksheets/*.xml`, incluidas las extensiones `x14:dataValidations`); la lista completa está en `EXCEL_FORMULA_MAP_REV00.csv` (columnas: hoja, celda, tipo, rol, fórmula, valor en caché, hojas referenciadas, IDs de observación, nota).
3. Escenarios del Anexo C: copiar el maestro a una carpeta de trabajo, cambiar las celdas indicadas, recalcular con LibreOffice y leer `L:S`.
4. Verificación de entrega en el repositorio (a ejecutar por el usuario): `ls -l 05_AUDITS/CLAUDE/` (tres archivos esperados) y `git status --short`.
