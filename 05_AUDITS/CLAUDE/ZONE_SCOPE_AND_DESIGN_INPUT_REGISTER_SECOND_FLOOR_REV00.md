# ZONE_SCOPE_AND_DESIGN_INPUT_REGISTER_SECOND_FLOOR_REV00

| Campo | Valor |
|---|---|
| Proyecto | ACR José Peñalba 2026 — Hotel, La Villa de Los Santos, Los Santos, Panamá (localidad declarada en los informes de los auxiliares; fuente primaria no adjunta, ver DI-A01) |
| Alcance | SECOND FLOOR exclusivamente |
| Documento | Revisión de alcance de zona y registro de entradas de diseño |
| Revisión / fecha | REV00 — 2026-12-06 |
| Rol | Ingeniero HVAC principal y coordinador técnico |
| Estado | **PROVISIONAL.** No contiene carga, CFM, dimensiones convertidas, ductos, terminales ni modelo de equipo. |
| Compañero | `ENGINEERING_DECISIONS_LOG_SECOND_FLOOR_REV00.csv` (IDs `DEC-xxx`) |
| Originales | DWG, DXF y Excel maestro: **no modificados** (solo huella SHA-256; ver §1.2). |
| Destino | `05_AUDITS/CLAUDE/` |

**Vocabulario de estados.** `VERIFICADO` = reproducible o con fuente primaria. `DERIVADO` = calculado a partir de datos registrados. `DECLARADO` = afirmado en un informe auxiliar, fuente primaria no adjunta. `PROPUESTO` = sugerencia sin aprobar, no usable. `PENDIENTE` / `NO VERIFICABLE` = no existe dato defendible. `CONFLICTO` = fuentes en desacuerdo. `EXCLUIDO` = no es dato del proyecto. `NV` = no verificable con la evidencia actual.

---

## 0. Resumen ejecutivo

**Decisión provisional de zona (ZT-2F-01).** Universo de la zona: las 8 celdas con bloque de cama (R2-01, R2-05, R2-11, R2-14, R2-24, R2-25, R2-31, R2-35) más sus 8 baños privados (R2-02, R2-08, R2-09, R2-18, R2-20, R2-22, R2-32, R2-34), tratadas como **una zona de diseño**: una agregación de carga, un caudal de suministro, un sistema. Quedan fuera el corredor R2-13, la escalera R2-26, 6 celdas con símbolo X, 9 celdas de uso desconocido y los 2 baños públicos o de servicio. La decisión **no está congelada**: depende de siete datos de frontera (§9, prioridad P0) y trae reglas de reducción pre-registradas (§6.4) que llegan hasta una habitación con su baño.

**Lo que el encargo daba por existente y todavía no existe.**

1. *Dimensiones verificadas del auxiliar CAD (punto 4).* Los tres archivos de ese auxiliar (`ROOM_GEOMETRY_SECOND_FLOOR_REV00.csv`, `SECOND_FLOOR_ENTITY_INVENTORY_REV00.csv`, `AUDIT_GEOMETRY_SECOND_FLOOR_REV00.md`) no están en el paquete. Solo hay valores en unidades de dibujo (u²), citados de segunda mano en `HOTEL_SECOND_FLOOR_ZONE_DEFINITION_REV01.md`, con la escala sin verificar. Ninguna dimensión entra a cálculo.
2. *Condiciones verificadas por Gemini (punto 5).* Su informe verifica la estación candidata, la vigencia del RAV y la presión por altitud, pero **declara que no existe un DB/WB exterior defendible** y deja las condiciones interiores como rangos típicos por aprobar.
3. *Estados de las tablas del Excel (punto 5).* Los dos informes del Excel coinciden en que sus entradas son el ejemplo de Washington D.C.; la auditoría de datos precisa además que el libro solo calcula conducción por techo y pared. Difieren en el veredicto (QA estructural: 0 errores; auditoría de datos: no usar todavía). Para estados de tabla prevalece la auditoría de datos (§2, X3).

**Coherencia de la base de datos (punto 6).** No se puede cerrar: 0 de 9 eslabones de la cadena carga → caudal → psicrometría → ductos → terminales → UMA tienen insumos aprobados, y las fuentes de hoy usan bases distintas (unidades, clima, escala, nivel de evidencia). El registro de §7 se crea como base única.

**Bloqueantes principales.** (1) confirmación oficial de usos; (2) escala y dimensiones verificadas; (3) norte, orientación de fachadas y adyacencia; (4) significado de «zona térmica única»; (5) clima exterior de la estación ETESA 128-001; (6) envolvente, vidrio y alturas; (7) motor de cálculo utilizable. La lista completa tiene 27 entradas (§9).

**Siguiente paso.** Cerrar P0 con las seis preguntas de §9.2, recibir los tres archivos CAD que faltan y pedir a ETESA la serie horaria. No iniciar ningún cálculo antes de las compuertas C1 y C2 (§10).

---

## 1. Evidencia revisada

### 1.1 Inventario y uso en esta revisión

| Archivo | Procedencia | Qué aporta | Uso | Observación |
|---|---|---|---|---|
| `SECOND_FLOOR_PLAN_REV02.pdf` | Plano (AutoCAD 2027, 1 página A1, plotter 2026-12-04) | Distribución arquitectónica | Contexto cualitativo | Capa de texto: solo «A», «B» y «Second Floor Plan». Sin rótulos de recintos, cotas, flecha norte ni escala gráfica (inspección visual a baja resolución). Marcas de corte A–A y B–B presentes; los cortes no se entregaron. |
| `ACC_José_Peñalba.dwg`, `ACR_Jose_Penalba_REV00.dxf` | Originales CAD | Geometría fuente | Solo huella y cabecera DXF | No se abrieron para inventario (tarea del auxiliar CAD). Los nombres difieren (ACC frente a ACR): procedencia DXF ← DWG sin confirmar. |
| `HOTEL_SECOND_FLOOR_ZONE_DEFINITION_REV01.md`, `ROOM_LOAD_INPUT_GAPS_REV01.csv` | Auxiliar de zonas / CAD | 35 celdas candidatas, clasificación, vacíos por celda | Evidencia secundaria | Geometría en u², escala sin verificar. Declara que `AUDIT_GEOMETRY_SECOND_FLOOR_REV00.md` y su DXF no estaban en su paquete; se apoya en el CSV de geometría y el inventario de entidades, que tampoco están en este. |
| `ROOM_GEOMETRY_…`, `…ENTITY_INVENTORY_…`, `AUDIT_GEOMETRY_…` | Auxiliar CAD | Dimensiones y entidades verificadas | **NO RECIBIDOS** | BLK-02. |
| `CLIMATE_AND_REGULATORY_DESIGN_BASIS_SECOND_FLOOR_REV01_md.md` | Gemini | Estación candidata, RAV, rangos interiores propuestos | Evidencia secundaria | Sin DB/WB exterior; páginas del RAV y Tabla 4.3.3 sin leer. |
| `AUDIT_EXCEL_MASTER_REV00.md`, `EXCEL_FORMULA_MAP_REV00.csv` (837 filas), `PROJECT_WORKBOOK_IMPLEMENTATION_PLAN_REV00.md` | Auditoría de datos del maestro | AUD-01 a AUD-17, plan de copia de trabajo | Evidencia de estado del Excel | Autoría por auxiliar no indicada en los archivos. |
| `QA_EXCEL_MASTER_REV00.md`, `EXCEL_FORMULA_COVERAGE_REV00.csv` (146 filas) | Auditoría estructural del maestro | Inventario, cobertura de fórmulas, entradas de ejemplo | Evidencia de estado del Excel | `QA_EXCEL_MASTER_REV00.md` llegó solo como texto en contexto, no como archivo en disco. |
| `CATALOG_CLASSIFICATION_AND_AHU_MATRIX_REV00.md`, `CATALOG_DATA_GAPS_REV00.csv` (42), `DIFFUSER_CATALOG_MATRIX_REV00.csv` (17) | Auxiliar de catálogos | Lista corta documental de UMA y difusores, vacíos de selección | Evidencia de catálogos | No selecciona equipo. Conflictos de catálogo abiertos (GAP-027, 028, 034). |
| `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` | Libro maestro | Motor de cálculo candidato | No abierto; solo huella | Sus entradas son el ejemplo de Washington D.C. (`EXCLUIDO`). |

### 1.2 Huellas SHA-256 (copias recibidas en esta sesión)

| Archivo | SHA-256 |
|---|---|
| `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` | `b09070b9e3a019084454cbaa3c6346d84446edab80aa54e7d5adcab4d8ac45cd` |
| `ACC_José_Peñalba.dwg` | `b47fbbfe0f82de4e1ede8a5935e072aca9b3cbd8674dfb4857fff0adb6006d1e` |
| `ACR_Jose_Penalba_REV00.dxf` | `fa805ef06e818628bc4ab913a90857b314b9183729b751c7d26d77ca0e9d7b9a` |
| `SECOND_FLOOR_PLAN_REV02.pdf` | `e42b752859b2e792ce1d46d08acc9a5401b0e3b506e23bb4fae75ac69cfad26c` |

### 1.3 Comprobaciones documentales ejecutadas

| # | Comprobación | Resultado |
|---|---|---|
| 1 | Huella del maestro frente a la citada en QA, AUDIT y PLAN | Coincide en los tres. |
| 2 | Conteo de celdas: 8 habitaciones + 8 baños privados + 2 baños públicos + 1 corredor + 1 escalera + 6 símbolos X + 9 desconocidas | Suma 35; `ROOM_LOAD_INPUT_GAPS_REV01.csv` tiene 35 filas. |
| 3 | Pares habitación ↔ baño privado | 8 de 8 enunciados; 1 condicional (R2-09: sin puerta detectada en geometría). |
| 4 | Presión a 16 m con atmósfera estándar | 101.133 kPa (29.865 inHg), 0.19 % bajo el nivel del mar. Coincide con Gemini (101.13 kPa, 29.86 inHg, menos de 0.2 %). |
| 5 | Cabecera del DXF (lectura de solo lectura) | `$INSUNITS = 1` (pulgadas), `$MEASUREMENT = 0`, `$LUNITS = 2`, `$ACADVER = AC1032`. `$EXTMIN/$EXTMAX` abarcan 267 × 75 u para todo el archivo. No se usan como huella del Second Floor ni como evidencia de escala (ver X6). |
| 6 | Suma de áreas crudas de las 16 celdas de la zona (§6.5) | Habitaciones 77.988 u²; baños 15.477 u²; total 93.465 u². Aritmética sobre datos secundarios; **no usable para carga**. |

### 1.4 Método y límites de lectura

La inspección del plano fue visual y cualitativa (rasterizado a 60 dpi solo para buscar rótulos, norte y escala). **No se midió nada en píxeles.** Los informes de los auxiliares se tomaron como evidencia sin repetir su trabajo. RAV, ETESA y catálogos no se re-verificaron contra sus fuentes primarias; sus estados son los que declaran los informes.

---

## 2. Discrepancias entre insumos que afectan la decisión

| ID | Qué dice cada fuente | Efecto | Tratamiento |
|---|---|---|---|
| X1 | El encargo habla de «dimensiones verificadas del auxiliar CAD»; esos archivos no están y la zona REV01 declara escala sin verificar. | No hay áreas, volúmenes ni perímetros utilizables. | BLK-02. Las cifras en u² se muestran solo como referencia relativa. |
| X2 | El encargo habla de «condiciones verificadas por Gemini»; Gemini declara que no puede fijar DB/WB exterior y deja el interior como rango típico. | Clima exterior e interior sin valor de cálculo. | BLK-11, BLK-12. «Abril / 15:00» queda como escenario de sensibilidad. |
| X3 | QA: 0 errores, coherencia de índice y dashboard PASS. AUDIT: «no debe usarse todavía como base de un cálculo de proyecto» (AUD-01 a 03 críticos). | Alcances distintos: QA mide estructura; AUDIT contrasta datos con la fuente. | Prevalece AUDIT para el estado de datos. Un PASS estructural no valida valores. |
| X4 | `03_TABLE_INDEX` marca `roof_cltd` como READY; AUDIT (AUD-06) muestra que no lo es; `14_LISTS` marca READY para tablas que `03` marca PROVISIONAL. | Ninguna tabla puede declararse READY. | DEC-021. |
| X5 | El DWG se llama `ACC_…` y el DXF `ACR_…`. | Procedencia del DXF sin confirmar. | DEC-029; confirmar con el auxiliar CAD. |
| X6 | Cabecera DXF: unidad de inserción = pulgadas. Una habitación con cama de ≈ 9 u² serían ≈ 9 in², físicamente imposible. | La bandera `$INSUNITS` no sirve como evidencia de escala. Hipótesis alternativas no verificadas y **no adoptadas**. | BLK-02: factor u → m con dos cotas independientes. |
| X7 | Gemini sugiere definir si el corredor se acondiciona y presuriza en positivo; la zona REV01 lo excluye del suministro en primera pasada. | Decisión de diseño abierta que cambia las cargas por partición. | BLK-06. |
| X8 | La zona REV01 (§4) desaconseja un solo termostato para toda la planta; el encargo pide una sola zona térmica. | Dos lecturas de «zona» (diseño o control). | DEC-003 y BLK-05. |
| X9 | Gemini exige acotar con dos escenarios (alta carga sensible, abril 15:00; alta carga latente, mayo / octubre); el libro no tiene módulo latente (latente fijo en 0). | El segundo escenario no se puede calcular con el libro. | BLK-16. |
| X10 | Unidades: libro en °F, Btu/h, ft²; Gemini en SI; catálogos en m³/h, CFM, Pa, in.w.g. y kW. | Riesgo de conversiones repetidas. | DEC-023 y BLK-17. |
| X11 | Gemini REV01 «integra la localidad confirmada» mediante un Site Data Addendum que no está adjunto. | Localidad sin fuente primaria en el paquete. | DI-A01 `DECLARADO`. |
| X12 | El informe de catálogos cita `GROUND_FLOOR_PLAN_REV02.pdf`; no está en este paquete. | Sin condición bajo la planta. | BLK-07. |

---

## 3. Alcance y criterios de zona

### 3.1 Definiciones operativas

- **Zona de diseño (ZD).** Conjunto de recintos para el que se agrega la carga y se dimensiona un caudal de suministro y un sistema.
- **Zona de control (ZC).** Conjunto de recintos regulado por un único termostato o sensor.
- **«Zona térmica única» del encargo.** Se interpreta de forma provisional como **ZD única** (una carga, un caudal, una UMA), no como ZC única. La interpretación debe confirmarla el profesor (BLK-05). Si exige un solo termostato, se aplica la regla R3 (§6.4).
- **Continua.** Dos recintos son continuos si comparten cerramiento o puerta, o si los une un camino de aire único y declarado. Un tercer espacio de uso no declarado **no** crea continuidad.

### 3.2 Niveles de evidencia de uso

| Nivel | Definición | Ejemplo en este plano |
|---|---|---|
| U3 | Rotulado o en un cuadro oficial (arquitecto, profesor) | Ninguno hasta hoy |
| U2 | Bloque CAD nombrado dentro de celda cerrada (CAMA, CAMA1.5, CAMA1B, INO-1, LAV-2, urinario), según el inventario de entidades citado en la zona REV01 | 8 habitaciones, 10 baños |
| U1 | Solo geometría o símbolo | Corredor, escalera, celdas con X |
| U0 | Sin evidencia | 9 celdas desconocidas |

Regla: entra a una zona solo lo que es **U2 o superior**. Antes del cálculo final cada miembro necesita U3 (C-ZONA-1).

### 3.3 Criterios de comparación

| ID | Criterio | Tipo |
|---|---|---|
| C1 | Todos los miembros con evidencia de uso U2 o superior | Eliminatorio |
| C2 | Continuidad espacial según §3.1 | Evaluable con BLK-03 |
| C3 | Homogeneidad de exposición y de perfil de carga (orientación, ocupación, horario) | Evaluable con BLK-04 |
| C4 | Compatibilidad con un control representativo | Depende de BLK-05 |
| C5 | Calidad geométrica (banderas `LOW_RECT_FILL`, `USES_INFERRED_CLOSURE`, linework no muro) | Informativo |
| C6 | Ajuste de escala a la cadena de equipos (§6.6) | Evaluable con la carga |
| C7 | Número de bloqueantes que dependen de la alternativa | Informativo |
| C8 | No exige suponer el uso de espacios sin rótulo ni documentación | Eliminatorio |

---

## 4. Evaluación de alternativas

| Alt. | Descripción | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|
| A | Planta completa (35 celdas y circulación) | No | Parcial | No | No | Parcial | NV | Muy alto | No | Descartada |
| B | Solo el corredor R2-13 | No | Sí | NV | NV | Parcial | NV | Alto | No | Descartada como zona principal; queda como condición de contorno |
| C | Una habitación con su baño privado | Sí | Sí | Sí | Sí | Según celda | NV | Medio | Sí | **Respaldo** (mínimo defendible) |
| D | Subconjunto contiguo de habitaciones con exposición homogénea y sus baños | Sí | NV | NV | Parcial | Parcial | NV | Medio-alto | Sí | Preferible si cierran BLK-03 y BLK-04; hoy no evaluable |
| E | Las 8 habitaciones y sus 8 baños privados | Sí | NV (probable fallo) | No probable | No | Parcial | NV | Alto | Sí | **Universo provisional** |
| F | E más el corredor R2-13 para forzar continuidad | No | Sí (probable) | No | No | Parcial | NV | Muy alto | No | Descartada salvo U3 del corredor |

**Lectura.**

- Ninguna alternativa cumple todos los criterios con la evidencia de hoy. A, B y F fallan un criterio eliminatorio.
- E es la única opción en la que los 16 miembros tienen respaldo documental (U2) y que conserva el alcance que implica el encargo (redes de ductos y varios terminales, no un solo difusor). Por eso es el universo provisional.
- E es débil en C2 y C3: las fachadas registradas van de 0.00 a 7.21 u, R2-14 es interior, y la inspección visual del plano sugiere habitaciones repartidas en franjas separadas por circulación. Por eso nace con reglas de reducción y no como frontera cerrada.
- C pasa más criterios pero no se puede declarar adecuada para la cadena de equipos sin caudal. La relación de áreas entre E y una unidad media (habitación con su baño) es de ≈ 8 a 1 (sobre u² crudos), de modo que elegir C o E cambia el orden de magnitud del caudal. La compuerta de §6.6 debe pasar antes de congelar cualquiera de las dos.
- D es la mejor opción teórica y hoy no se puede evaluar: faltan la matriz de adyacencia y el norte.

---

## 5. Qué recintos pueden compartir control y cuáles se excluyen o separan

| Grupo | Celdas | Evidencia | Tratamiento | Razón | Cambia si… |
|---|---|---|---|---|---|
| G1 Habitaciones | R2-01, R2-05, R2-11, R2-14, R2-24, R2-25, R2-31, R2-35 | U2 (bloque CAMA, CAMA1.5 o CAMA1B) | **Incluir.** Pueden compartir criterio de control: mismo tipo de ocupación (huésped) y mismo conjunto de consignas, una vez aprobadas. | Único grupo con bloque de cama documentado en celda cerrada. | El arquitecto declara otro uso para alguna celda (R1). |
| G2 Baños privados | R2-02, R2-08, R2-09, R2-18, R2-20, R2-22, R2-32, R2-34 | U2 (INO-1 y LAV-2) | **Incluir como satélite** de su habitación, sin termostato propio; su aire se trata en el balance de extracción. | Pareados con una habitación por puerta. | R2-09 solo entra si se confirma su puerta a R2-11. |
| G3 Baños públicos o de servicio | R2-15, R2-30 | Uso sanitario U2; carácter público U1 | **Separar:** extracción dedicada, sin aporte de suministro a la zona. | Puerta solo al corredor; no están pareados con ninguna cama. | El arquitecto los declara parte de una habitación. |
| G4 Corredor | R2-13 | U1 | **Excluir de la zona;** se trata como condición de contorno. | Uso por geometría; si se acondiciona es otra zona o subzona (BLK-06). | Se confirma U3 y decisión de acondicionamiento. |
| G5 Escalera | R2-26 | U1 | **Excluir.** | Continuidad vertical y presurización sin verificar. | Criterio de seguridad humana lo exige. |
| G6 Celdas con X | R2-03, R2-06, R2-12, R2-19, R2-27, R2-28 | U1 | **Excluir** hasta que el arquitecto declare su función. Relevantes para adyacencia y para el paso de ductos. | Uso (ducto, plomería, ascensor o vacío) no verificable. | Se declara función y continuidad vertical. |
| G7 Desconocidas | R2-04, R2-07, R2-10, R2-16, R2-17, R2-21, R2-23, R2-29, R2-33 | U0 | **Excluir.** No se asumen cuartos técnicos ni espacio para la UMA. | Sin fixtures, mayormente celdas pequeñas o sin puerta. | Confirmación de uso por el arquitecto. |

Miembros condicionales dentro de G1 y G2: R2-14 es interior (sin fachada), comparte consigna pero no el perfil de carga. R2-01, R2-11 y R2-35 tienen geometría con banderas (§6.5).

---

## 6. Decisión provisional de zona

### 6.1 Decisión

**ZT-2F-01 — PROVISIONAL, vigente hasta la compuerta C1.** Zona de diseño formada por G1 y G2: 8 habitaciones y 8 baños privados. Se calcula como un bloque (una carga, un caudal, un sistema). El control terminal por habitación queda como decisión aparte (DEC-027): esta decisión no afirma que un solo termostato sea técnicamente adecuado para las 8 habitaciones.

### 6.2 Límites e inclusiones

- Habitaciones: R2-01, R2-05, R2-11, R2-14, R2-24, R2-25, R2-31, R2-35.
- Baños privados: R2-02, R2-08, R2-09 (condicional), R2-18, R2-20, R2-22, R2-32, R2-34.
- Frontera: los cerramientos de esos 16 recintos. Hacia el corredor, la escalera y los ejes no se asume temperatura adyacente: es dato pendiente (DI-C04, DI-D03).

### 6.3 Exclusiones

R2-13 (corredor), R2-26 (escalera), R2-03, R2-06, R2-12, R2-19, R2-27, R2-28 (símbolo X), R2-04, R2-07, R2-10, R2-16, R2-17, R2-21, R2-23, R2-29, R2-33 (uso desconocido), R2-15 y R2-30 (baños públicos o de servicio, con extracción dedicada).

### 6.4 Condiciones y reglas de reducción pre-registradas

**Condiciones para congelar la zona (compuerta C1).**

| ID | Condición | Dato que la cierra |
|---|---|---|
| C-ZONA-1 | Cada habitación y cada par habitación-baño con evidencia U3 | BLK-01 |
| C-ZONA-2 | Continuidad según §3.1, demostrada con matriz de adyacencia | BLK-03 |
| C-ZONA-3 | Homogeneidad: orientación de cada fachada | BLK-03, BLK-04 |
| C-ZONA-4 | Escala y áreas verificadas | BLK-02 |
| C-ZONA-5 | Interpretación de «zona térmica única» confirmada | BLK-05 |
| C-ZONA-6 | Compuerta de ajuste de escala superada (§6.6) | Carga, tras C2 |

**Reglas de reducción** (se aplican en orden, sin reabrir la discusión):

- **R1.** Si una habitación no obtiene U3, se retira esa habitación con su baño. No se sustituye por otra celda.
- **R2.** Si la continuidad estricta no se cumple, la zona se reduce al mayor subconjunto de habitaciones estrictamente contiguas. No se incorpora R2-13 ni ningún recinto U1 o U0 para forzar continuidad sin U3.
- **R3.** Si el profesor exige un solo termostato o falla la homogeneidad, la zona se reduce al subconjunto con la misma exposición. Si no existe un subconjunto de dos o más habitaciones, se pasa a la alternativa C.
- **R4.** Si la zona resultante no pasa §6.6 por abajo, no se fuerza un equipo: se reevalúa la agrupación (ampliando solo con recintos U2 o superior) o el tipo de terminal, y se registra la decisión.
- **R5 (ancla por defecto de la alternativa C).** R2-31 con R2-32. Criterio: sin banderas de geometría, puerta al baño detectada, bloque CAMA1.5 documentado y la fachada más larga entre las celdas sin bandera (3.63 u), de modo que la cadena de cálculo trabaje con envolvente. Es un ancla técnica, no una elección del profesor, y se cambia sin costo si él asigna otra.

### 6.5 Geometría cruda disponible (secundaria, **no usable para cálculo**)

Fuente: `HOTEL_SECOND_FLOOR_ZONE_DEFINITION_REV01.md` y `ROOM_LOAD_INPUT_GAPS_REV01.csv`. Unidades de dibujo (u), escala sin verificar. Sin conversión a m² ni ft².

| Celda | Tipo | Par | Área (u²) | Fachada (u) | Banderas según REV01 |
|---|---|---|---:|---:|---|
| R2-01 | Habitación (CAMA) | R2-02 | 9.205 | 6.22 | Boundary mayormente no muro |
| R2-05 | Habitación (CAMA1.5) | R2-08 | 11.330 | 3.21 | — |
| R2-11 | Habitación (CAMA) | R2-09 | 11.892 | 6.94 | LOW_RECT_FILL; boundary marcado; puerta al baño incompleta |
| R2-14 | Habitación (CAMA), interior | R2-18 | 9.060 | 0.00 | — |
| R2-24 | Habitación (CAMA) | R2-22 | 8.310 | 3.02 | — |
| R2-25 | Habitación (CAMA) | R2-20 | 9.155 | 2.71 | — |
| R2-31 | Habitación (CAMA1.5) | R2-32 | 10.023 | 3.63 | — |
| R2-35 | Habitación (CAMA1B) | R2-34 | 9.013 | 7.21 | USES_INFERRED_CLOSURE |
| R2-02 | Baño privado | R2-01 | 1.950 | n/d | Cerramiento inferido |
| R2-08 | Baño privado | R2-05 | 2.186 | 2.23 | LOW_RECT_FILL |
| R2-09 | Baño privado | R2-11 | 1.387 | n/d | SMALL_CELL; `doors_count = 0`; boundary mayormente no muro |
| R2-18 | Baño privado | R2-14 | 1.800 | n/d | Cerramiento inferido |
| R2-20 | Baño privado | R2-25 | 1.800 | n/d | Cerramiento inferido |
| R2-22 | Baño privado | R2-24 | 1.800 | n/d | Cerramiento inferido |
| R2-32 | Baño privado | R2-31 | 2.277 | n/d | Cerramiento inferido |
| R2-34 | Baño privado | R2-35 | 2.277 | n/d | Cerramiento inferido |

Totales aritméticos sobre estos valores: habitaciones 77.988 u², baños 15.477 u², conjunto 93.465 u².

### 6.6 Compuerta de ajuste de escala a la cadena de equipos

Una vez exista caudal de suministro de la zona resultante, debe caer dentro del rango publicado de al menos una familia candidata, a la presión de diseño. No se selecciona equipo aquí; el rango solo prueba que el alcance de zona y la cadena de equipos son compatibles.

| Familia | Rango publicado de caudal | Observación |
|---|---|---|
| YORK YPS | 500–5,100 m³/h (≈ 294–3,001 CFM, conversión) | Suspendida; sin ESP publicado |
| YORK YAH | 1,500–15,000 m³/h (≈ 883–8,828 CFM, conversión) | La «presión total externa nominal» no es ESP |
| YORK YSM | 1,200–99,180 m³/h (≈ 706–58,386 CFM, conversión) | ESP máximo de familia 1,000 Pa |
| Carrier 39M | 1,500–60,500 CFM nominales | Selección final vía AHUBuilder |
| FB (Bohn) | 1,000–8,500 CFM nominales | FB200: 8,000 frente a 8,500 CFM, conflicto abierto |

Fuente: `CATALOG_CLASSIFICATION_AND_AHU_MATRIX_REV00.md`. Las conversiones a CFM son del propio informe y no son rating del fabricante.

### 6.7 Qué invalida o cambia la decisión

La decisión se reabre si ocurre cualquiera de estos eventos: el arquitecto declara otro uso para una celda G1 o G2; la matriz de adyacencia no muestra continuidad; el profesor define «zona» como un solo termostato; el norte da exposiciones heterogéneas; el caudal de la zona cae fuera de todos los rangos de §6.6; o llega el informe CAD verificado y cambia la geometría.

---

## 7. Registro de entradas de diseño (base única de datos)

Reglas: una fila, un valor, una fuente. Lo que aparece en «Referencia» **no se usa** hasta que pase a «Valor de cálculo» con estado `VERIFICADO`, `DERIVADO` o aprobación firmada en la bitácora. Todo número de la memoria debe citar un ID `DI-` o un cálculo (`CALC-`) construido solo con IDs `DI-`.

### A. Identidad y geometría

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-A01 | Proyecto y localidad | texto | Hotel, La Villa de Los Santos, distrito y provincia de Los Santos, Panamá | — | `DECLARADO` | Zona REV01; Gemini REV01 (Site Data Addendum no adjunto) | Clima, RAV |
| DI-A02 | Plano base | archivo | `SECOND_FLOOR_PLAN_REV02.pdf` (SHA-256 en §1.2) | — | `VERIFICADO` (huella) | Paquete | — |
| DI-A03 | Factor de escala u → m | m/u | — | `$INSUNITS = 1` (pulgadas) incompatible con ≈ 9 u² por habitación (X6) | `NV` | Auxiliar CAD | BLK-02 |
| DI-A04 | Áreas netas por recinto | m² | — | u² de §6.5 | `NV` | Auxiliar CAD | BLK-02 |
| DI-A05 | Alturas piso–cielo y piso–piso | m | — | — | `PENDIENTE` | Arquitecto (cortes A–A y B–B no entregados) | BLK-08 |
| DI-A06 | Norte de proyecto | ° | — | — | `PENDIENTE` | Arquitecto, plano de situación | BLK-04 |
| DI-A07 | Orientación de cada fachada | N … NW | — | — | `PENDIENTE` (depende de DI-A06) | Auxiliar CAD | BLK-03 |
| DI-A08 | Matriz de adyacencia entre celdas | — | — | — | `PENDIENTE` | Auxiliar CAD | BLK-03 |
| DI-A09 | Usos oficiales de recintos | cuadro | — | Bloques CAMA, INO-1, LAV-2 (U2) | `PENDIENTE` (U3) | Arquitecto, profesor | BLK-01 |
| DI-A10 | Función de celdas X y escalera; continuidad vertical | texto | — | — | `PENDIENTE` | Arquitecto | BLK-01, BLK-22 |
| DI-A11 | Condición sobre y bajo la planta (cubierta, entrepiso) | texto | — | — | `PENDIENTE` | Arquitecto; `GROUND_FLOOR_PLAN_REV02.pdf` | BLK-07 |
| DI-A12 | Cota de piso terminado | m s.n.m. | — | 16 m (altitud de la estación 128-001, no del sitio) | `PENDIENTE` | Arquitecto | BLK-21 |

### B. Clima exterior

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-B01 | Estación de referencia | ID | — | ETESA 128-001 LOS SANTOS, 07°56′27″ N, 80°25′03″ O, 16 m s.n.m. | `DECLARADO` (candidata primaria) | Gemini REV01; ACP y MiAmbiente citados | BLK-11 |
| DI-B02 | Latitud para Tabla 6.4 | °N | — | 7°56′ N: banda 8 °N candidata | `PROPUESTO`; firma pendiente | Coordinador | BLK-15 |
| DI-B03 | DB exterior de diseño | °C / °F | — | — | `NO VERIFICABLE` (serie horaria no pública) | ETESA | BLK-11 |
| DI-B04 | WB coincidente, HR o punto de rocío | °C / °F | — | — | `NO VERIFICABLE` | ETESA | BLK-11 |
| DI-B05 | Mes y hora de diseño | — | — | «Abril / 15:00» como escenario de sensibilidad | `PROPUESTO`, sin verificar | Gemini REV01 §3 | BLK-11 |
| DI-B06 | Segundo escenario (alta carga latente: mayo u octubre) | — | — | — | `PENDIENTE` | ETESA | BLK-11, BLK-16 |
| DI-B07 | Rango diario DR; t0 = to − DR/2 | °C / °F | — | — | `NO VERIFICABLE` | ETESA | BLK-11 |
| DI-B08 | Presión barométrica | kPa | 101.13 (29.86 inHg) a 16 m, para chequeos manuales | Valor final con cota real (DI-A12) | `DERIVADO` (recalculado en §1.3) | Atmósfera estándar | BLK-21 |
| DI-B09 | Radiación solar horaria | W/m² | — | Modelo de cielo despejado ASHRAE para 7°56′ N; no hay piranómetro publicado | `PENDIENTE` (modelo) | Coordinador | BLK-11 |

### C. Condiciones interiores y uso

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-C01 | Temperatura interior de habitaciones | °C | — | 23–24 °C (rango típico de Gemini) | `PROPUESTO` | Profesor | BLK-12 |
| DI-C02 | HR interior de habitaciones | % | — | 50 ± 5 %, máximo 60 % (Gemini) | `PROPUESTO` | Profesor | BLK-12 |
| DI-C03 | Consigna con habitación desocupada | °C | — | 26–27 °C como ejemplo (Gemini) | `PROPUESTO` | Profesor | BLK-12 |
| DI-C04 | Acondicionamiento y presión del corredor | texto | — | Gemini: 24–25 °C y presión positiva; zona REV01: sin suministro en primera pasada | `CONFLICTO` | Profesor, diseñador | BLK-06 |
| DI-C05 | Personas por habitación | pers. | — | — | `PENDIENTE` | Profesor | BLK-13 |
| DI-C06 | Horarios de ocupación | h | — | — | `PENDIENTE` | Profesor | BLK-13 |
| DI-C07 | Iluminación | W/m² o W | — | — | `PENDIENTE` | Profesor | BLK-13 |
| DI-C08 | Equipos por recinto | W | — | — | `PENDIENTE` | Profesor | BLK-13 |

### D. Envolvente

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-D01 | Construcción de muros exteriores (ID `WBxx-xx` y U) | — | — | — | `PENDIENTE` | Arquitecto | BLK-09 |
| DI-D02 | Techo y cielo raso (ID y U) | — | — | — | `PENDIENTE` (depende de DI-A11) | Arquitecto | BLK-09 |
| DI-D03 | Particiones a corredor y entre habitaciones (U, diferencia de temperatura) | — | — | — | `PENDIENTE` | Arquitecto; BLK-06 | BLK-09 |
| DI-D04 | Ventanas y puertas exteriores: áreas, U, SHGC o SC, sombreado, vuelos | — | — | — | `PENDIENTE` | Arquitecto (cuadro de vanos) | BLK-10 |
| DI-D05 | Color o absorptancia (K) y factor de ventilación de techo (f) | — | — | — | `PENDIENTE` | Coordinador, con cita de la edición | BLK-09 |
| DI-D06 | Relación ventana-pared y proyección de vuelos (límite RAV) | — | — | Gemini: hasta 75 % con FP > 0.5 | `DECLARADO`, sin verificar en el PDF local | Arquitecto | BLK-10 |
| DI-D07 | Criterio de infiltración | — | — | — | `PENDIENTE` | Coordinador | BLK-14 |

### E. Ventilación y extracción

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-E01 | RAV Tabla 4.3.3, fila de habitaciones (hoteles, moteles y dormitorios) | L/s o CFM | — | — | `PENDIENTE` (leer en PDF local) | Coordinador | BLK-18 |
| DI-E02 | RAV Tabla 4.3.3, fila de baños (extracción) | L/s o CFM | — | — | `PENDIENTE` | Coordinador | BLK-18 |
| DI-E03 | Páginas del PDF del RAV para cada artículo y tabla | n.º | — | `[VERIFY IN LOCAL PDF]` | `PENDIENTE` | Coordinador | BLK-18 |
| DI-E04 | Vigencia del RAV (Res. JTIA 117 de 2013, G.O. 27472-A) | texto | Vigente según Gemini | Res. 005 de 2021 y G.O. 30155 solo designan comité | `DECLARADO` | Gemini REV01 §5 | — |
| DI-E05 | Balance de aire: exterior, extracción, transferencia, presiones relativas | — | — | — | `PENDIENTE` | Coordinador | BLK-20 |

### F. Aire y psicrometría

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-F01 | Temperatura de suministro o ΔT | °C | — | — | `PENDIENTE` (decisión de diseño) | Coordinador | BLK-19 |
| DI-F02 | Factor de calor sensible (SHR) | — | — | — | `PENDIENTE` (se deriva de la carga) | Coordinador | BLK-19 |
| DI-F03 | Estados de mezcla, entrada y salida del serpentín | °C, kg/kg | — | — | `PENDIENTE` | Coordinador | BLK-19 |
| DI-F04 | Fracción de aire exterior | % | — | — | `PENDIENTE` | Coordinador | BLK-20 |

### G. Distribución de aire

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-G01 | Tipo de cielo y altura de plenum | m | — | RAV 1.2.3: mínimo 30 cm libres bajo losa o viga con ductos ocultos (Gemini) | `DECLARADO`, sin verificar en el PDF local | Arquitecto | BLK-22 |
| DI-G02 | Rutas de ducto y ejes disponibles | texto | — | — | `PENDIENTE` | Arquitecto | BLK-22 |
| DI-G03 | Número de terminales y caudal por terminal | CFM o L/s | — | — | `PENDIENTE` | Coordinador | BLK-24 |
| DI-G04 | Alcance, NC y velocidad en zona ocupada | — | — | — | `PENDIENTE` | Profesor | BLK-24 |
| DI-G05 | Presión estática externa calculada | Pa o in.w.g. | — | — | `PENDIENTE` | Coordinador | BLK-25 |

### H. Sistema y UMA

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-H01 | Arquitectura: agua helada o DX | texto | — | — | `PENDIENTE` | Profesor | BLK-26 |
| DI-H02 | Datos de agua helada (temperaturas, caudal, ΔP) o de DX (refrigerante, circuitos, longitudes) | — | — | — | `PENDIENTE` | Profesor | BLK-26 |
| DI-H03 | Alimentación eléctrica | V, fases, Hz | — | — | `PENDIENTE` | Profesor | BLK-26 |
| DI-H04 | Ubicación, huella, accesos y espacio de servicio de la UMA | — | — | — | `PENDIENTE` | Arquitecto | BLK-26 |
| DI-H05 | Control y criterio acústico | — | — | — | `PENDIENTE` | Profesor | BLK-26 |
| DI-H06 | Salidas de selección del fabricante | — | — | — | `PENDIENTE` | Fabricantes | BLK-27 |

### I. Método y herramienta

| ID | Parámetro | Unidad exigida | Valor de cálculo | Referencia (no usable) | Estado | Fuente / responsable | Bloquea |
|---|---|---|---|---|---|---|---|
| DI-I01 | Edición de las tablas de carga (ES o EN) | — | — | El libro mezcla ambas | `PENDIENTE` | Coordinador | BLK-15 |
| DI-I02 | Estado del Excel maestro | — | No es fuente de datos del proyecto | Entradas = ejemplo de Washington D.C., 40 °N, julio, 14 h | `EXCLUIDO` | AUDIT, QA | BLK-16 |
| DI-I03 | Alcance del motor de cálculo | — | Solo conducción por techo y pared | Latente fijo en 0; sin vidrio, solar, personas, alumbrado, equipo, ventilación, infiltración ni particiones | `VERIFICADO` (auditoría) | AUDIT §10 | BLK-16 |
| DI-I04 | Sistema de unidades de cálculo | — | — | Libro en IP; Gemini en SI | `PENDIENTE` | Coordinador | BLK-17 |

---

## 8. Comprobación de coherencia de la base de datos (punto 6)

### 8.1 Bases que hoy no coinciden

| Dimensión | Geometría CAD | Excel maestro | Informe de Gemini | Catálogos |
|---|---|---|---|---|
| Unidades | u, sin escala | °F, Btu/h, ft² | SI, con tramos en IP | m³/h, CFM, Pa, in.w.g., kW |
| Clima | No aplica | Washington D.C., 40 °N, julio, 14 h (ejemplo) | Los Santos, sin valores | Condiciones de rating del fabricante (YAH: 27 / 19.5 °C y 35 / 28 °C con agua 7 / 12 °C; FB: 25 °C y 60 % HR; altitud de referencia YAH 5 m) |
| Evidencia | Secundaria | Tablas 6.1 y 6.4 con errores; PASS tecleados | Candidata y propuesta | Publicado o no publicado |
| Cobertura | No aplica | Solo conducción por techo y pared | No aplica | No aplica |

### 8.2 Cadena de cierre

| N.º | Eslabón | Insumos | Prueba de cierre | Estado hoy |
|---|---|---|---|---|
| 1 | Geometría → áreas y volúmenes | DI-A03 a DI-A05 | Dos cotas independientes dan el mismo factor de escala; Σ áreas de recintos = área de zona | No ejecutable |
| 2 | Clima y consignas → estados psicrométricos | DI-B03 a DI-B08, DI-C01, DI-C02 | Los mismos estados y la misma presión se usan en carga, psicrometría y rating del serpentín | No ejecutable |
| 3 | Envolvente y ganancias internas → carga sensible y latente | DI-C05 a DI-C08, DI-D01 a DI-D07, DI-E01 a DI-E02 | Componentes suman al total; ningún valor de ejemplo; sensible + latente = total | No ejecutable. El libro solo cubre techo y pared, con latente fijo en 0 |
| 4 | Carga → SHR, ΔT de suministro → caudal de suministro | DI-F01 a DI-F03 | Qs = f(caudal, ΔT) con la misma presión; el balance de humedad cierra con QL | No ejecutable |
| 5 | Aire exterior y extracción → balance de aire | DI-E01 a DI-E05, DI-F04 | Aire exterior ≥ mínimo RAV; extracción y presiones relativas coherentes | No ejecutable (Tabla 4.3.3 sin leer) |
| 6 | Caudal → ductos y presión estática | DI-G01, DI-G02, DI-G05 | Caudales por tramo suman el caudal de suministro; presión a caudal de diseño | No ejecutable |
| 7 | Caudal → terminales | DI-G03, DI-G04 | Σ caudal de terminales = caudal de suministro (tolerancia registrada); selección por caudal real, no por m² | No ejecutable |
| 8 | Carga total y sensible, caudal, presión, estados de entrada → UMA | DI-H01 a DI-H06 | Capacidad total y sensible del serpentín ≥ carga de zona más ganancias de ducto y ventilador al estado de entrada; presión del ventilador ≥ presión del sistema | No ejecutable |
| 9 | UMA → planta (agua helada o DX) | DI-H01, DI-H02 | Capacidad y condiciones de planta compatibles con el serpentín seleccionado | No ejecutable |

### 8.3 Reglas de base única

1. Todo valor numérico de la memoria cita un ID `DI-` o un `CALC-` construido solo con IDs `DI-`.
2. Un cambio en un `DI-` se registra en la bitácora con versión y obliga a recalcular todo lo que depende de él.
3. Cada dato conserva su unidad de fuente. La conversión se hace una sola vez, en el registro, con el factor citado. Un CFM convertido desde m³/h se rotula «conversión», no «rating publicado».
4. Una sola presión barométrica y un solo conjunto de estados interiores y exteriores para carga, psicrometría, serpentín y comparación con catálogos.
5. Las capacidades de catálogo se usan a sus condiciones de rating o mediante la salida de selección del fabricante. No se interpolan ni se mezclan presiones de distinto tipo (total, estática, externa total, ESP de sistema).
6. Ningún valor del libro maestro entra al registro mientras `DI-I02` esté `EXCLUIDO`. Cuando el libro se use, su resultado se rotula «PARCIAL — conducción por techo y pared».
7. Ningún número latente sale del libro actual: el valor de latente es un 0 tecleado.
8. Los estados `READY` solo existen con evidencia por fila (plan del libro, regla 4).

### 8.4 Veredicto

**La coherencia de base no se puede cerrar hoy.** Los nueve eslabones están sin insumos aprobados y las cuatro fuentes se apoyan en bases distintas. Este registro sustituye a las bases paralelas: hasta que cada `DI-` pase a `VERIFICADO` o `DERIVADO`, ninguna cifra de carga, caudal, ducto, terminal o UMA es admisible.

---

## 9. Datos bloqueantes priorizados

Prioridad por dependencia: P0 detiene la frontera de zona; P1 detiene cualquier cifra de carga; P2 detiene caudal y psicrometría; P3 detiene ductos y terminales; P4 detiene la UMA. Ningún vacío se rellena con un supuesto: mientras el dato no llegue, la fila queda abierta.

### 9.1 Lista

| Prio. | ID | Dato bloqueante | Qué detiene | Fuente aceptable | Responsable | Prueba de cierre |
|---|---|---|---|---|---|---|
| P0 | BLK-01 | Confirmación oficial de usos: 8 habitaciones, 8 pares de baño, celdas U0 y U1 | Frontera de zona | Cuadro de áreas o confirmación escrita del arquitecto o profesor | Profesor, arquitecto | U3 por recinto, firmado en la bitácora |
| P0 | BLK-02 | Escala verificada y dimensiones verificadas; entrega de `ROOM_GEOMETRY`, `ENTITY_INVENTORY` y `AUDIT_GEOMETRY` | Áreas, volúmenes, toda carga | Cota rotulada o cuadro del arquitecto, con método del informe CAD | Auxiliar CAD | Dos cotas independientes dan el mismo factor u → m; archivos recibidos |
| P0 | BLK-03 | Matriz de adyacencia entre celdas y orientación de cada fachada | Continuidad y homogeneidad | Informe CAD | Auxiliar CAD | Matriz entregada; continuidad evaluada con §3.1 |
| P0 | BLK-04 | Norte de proyecto | Orientación, ganancia solar | Plano de situación o declaración del arquitecto | Arquitecto | Ángulo registrado en DI-A06 |
| P0 | BLK-05 | Significado de «zona térmica única» (zona de diseño o de control) y concepto de control terminal | Regla R3 | Respuesta del profesor | Profesor | Decisión registrada en DEC-003 |
| P0 | BLK-06 | Acondicionamiento y presión del corredor y la escalera | Cargas por partición | Criterio del profesor o del diseñador de la edificación | Profesor | DI-C04 sin conflicto |
| P0 | BLK-07 | Condición sobre y bajo la planta, cortes A–A y B–B, planta baja | Techo, entrepiso, alturas | Cortes y `GROUND_FLOOR_PLAN_REV02.pdf` | Arquitecto | DI-A11 declarado |
| P1 | BLK-08 | Alturas piso–cielo y piso–piso | Volumen, ductos sobre cielo | Cortes | Arquitecto | DI-A05 con fuente |
| P1 | BLK-09 | Muros, techo, cielo y particiones: construcciones y U | Conducción | Cuadro de acabados o especificación | Arquitecto | IDs `WBxx-xx` y U asignados con evidencia |
| P1 | BLK-10 | Vanos: áreas, U, SHGC o SC, sombreado y vuelos | Conducción y ganancia solar por vidrio | Cuadro de vanos | Arquitecto | DI-D04 y DI-D06 completos |
| P1 | BLK-11 | Clima exterior verificado de ETESA 128-001 (serie horaria, percentil 1.0 %, escenarios sensible y latente) | Estados psicrométricos, toda carga | Serie horaria entregada por ETESA | Coordinador | DI-B03 a DI-B07 `VERIFICADO` |
| P1 | BLK-12 | Condiciones interiores aprobadas (temperatura, HR, consigna desocupada) | Estados psicrométricos | Criterio de proyecto firmado | Profesor | DI-C01 a DI-C03 aprobados |
| P1 | BLK-13 | Ocupación, iluminación, equipos y horarios | Cargas internas | Criterio de proyecto | Profesor | DI-C05 a DI-C08 completos |
| P1 | BLK-14 | Criterio de infiltración | Carga latente y sensible | Método y fuente citados | Coordinador | DI-D07 con fuente |
| P1 | BLK-15 | Banda de latitud firmada y edición de tablas (ES o EN) | Tabla 6.4 | Decisión firmada | Coordinador | DEC-019 y DI-I01 cerradas |
| P1 | BLK-16 | Motor de cálculo: el maestro está bloqueado por AUD-01 a AUD-07 y no tiene módulos de vidrio, solar, personas, alumbrado, equipo, ventilación, infiltración, particiones ni latente | Toda cifra de carga | Candidata corregida con pruebas T-01 a T-19, o cálculo manual trazable | Coordinador | Compuertas G1 a G4 del plan del libro, o método alterno aprobado |
| P1 | BLK-17 | Sistema de unidades de cálculo | Conversiones | Decisión registrada | Coordinador | DEC-023 cerrada |
| P2 | BLK-18 | RAV Tabla 4.3.3 (habitaciones y baños) y páginas del PDF | Aire exterior y extracción | PDF local del RAV | Coordinador | DI-E01 a DI-E03 |
| P2 | BLK-19 | Temperatura de suministro o ΔT y condiciones del serpentín | Caudal de suministro | Criterio de diseño documentado | Coordinador | DI-F01 a DI-F03 |
| P2 | BLK-20 | Fracción de aire exterior; balance de extracción, transferencia y presiones | Caudal, serpentín | Cálculo trazable con DI-E | Coordinador | DI-E05 y DI-F04 |
| P2 | BLK-21 | Cota de piso terminado y presión barométrica final | Psicrometría | Arquitecto; recálculo | Arquitecto | DI-A12 y DI-B08 finales |
| P3 | BLK-22 | Cielo, plenum, rutas y ejes con función declarada; RAV 1.2.3 | Ductos | Plano de cielos, arquitecto | Arquitecto | DI-A10, DI-G01, DI-G02 |
| P3 | BLK-23 | Estrategia de retorno y transferencia (puertas, rejillas, corredor) con criterio de fuego y acústica | Ductos, terminales | Decisión de diseño | Coordinador | Decisión registrada |
| P3 | BLK-24 | Número de terminales, caudal por terminal, alcance y NC; unidades de presión de las tablas Laminaire | Selección de difusores | Cálculo de distribución; GAP-032 | Coordinador | DI-G03, DI-G04 |
| P3 | BLK-25 | Presión estática externa calculada a caudal de diseño | Ventilador de la UMA | Cálculo de ductos y accesorios | Coordinador | DI-G05 |
| P4 | BLK-26 | Arquitectura (agua helada o DX), alimentación eléctrica, ubicación y servicio de la UMA, control y acústica | Selección de UMA y planta | Criterio de proyecto, arquitecto | Profesor, arquitecto | DI-H01 a DI-H05 |
| P4 | BLK-27 | Salidas de selección del fabricante y conflictos de catálogo (FB200, YMB, L-PC1-DR) | Capacidad certificada | AHUBuilder, YORK, Bohn, Laminaire | Fabricantes | DI-H06; GAP-027, 028, 034 cerrados |

### 9.2 Seis preguntas para cerrar P0

1. ¿«Zona térmica única» significa un solo termostato o un solo sistema (una carga, un caudal, una UMA)?
2. ¿Las 8 celdas con cama son habitaciones de huéspedes y cada una tiene el baño que indica la zona REV01 (R2-09 con R2-11 incluido)?
3. ¿Cuál es el norte del proyecto y qué cota de referencia permite fijar la escala del dibujo?
4. ¿El corredor se acondiciona, y a qué presión relativa respecto de las habitaciones?
5. ¿El Second Floor es el último nivel? ¿Qué hay debajo (planta baja y su uso)?
6. ¿Quién gestiona la serie horaria de ETESA 128-001 y en qué fecha se espera?

---

## 10. Compuertas de proceso

| Compuerta | Se pasa cuando | Habilita |
|---|---|---|
| C1 Zona congelada | BLK-01 a BLK-07 cerrados y ZT-2F-01 confirmada o reducida por R1 a R5 | Levantamiento de insumos de carga |
| C2 Entradas de carga aprobadas | BLK-08 a BLK-17 cerrados; cada `DI-` de A, B, C y D con valor de cálculo y fuente | Cálculo de carga sensible y latente |
| C3 Carga aceptada | Carga revisada con chequeo independiente; si se usa el libro, compuertas G1 a G4 de su plan; resultado rotulado según su alcance real | Caudal de suministro |
| C4 Aire y psicrometría cerrados | BLK-18 a BLK-21 cerrados; eslabones 2, 4 y 5 de §8.2 en verde | Distribución |
| C5 Distribución y terminales cerrados | BLK-22 a BLK-25 cerrados; eslabones 6 y 7 en verde | Selección de UMA |
| C6 UMA y planta | BLK-26 y BLK-27 cerrados; eslabones 8 y 9 en verde | Memoria final con cifras |

Hoy no se ha pasado ninguna compuerta.

---

## 11. Índice de la memoria final (borrador)

Regla de redacción: los capítulos 6 a 11 contienen solo estructura y marcadores `[RESULTADO PENDIENTE — DI/CALC]`. No se escribe ninguna cifra que no esté en este registro con estado `VERIFICADO` o `DERIVADO`.

| Cap. | Título | Contenido | Insumos | Estado de redacción hoy |
|---|---|---|---|---|
| 0 | Portada y control de documento | Revisiones, huellas de archivos, responsables | §1.2 | Redactable |
| 1 | Alcance y definición de zona | Definiciones, criterios, alternativas, decisión ZT-2F-01 y reglas de reducción | §3 a §6 | Redactable como provisional |
| 2 | Base documental y trazabilidad | Inventario de evidencia, discrepancias, niveles de evidencia | §1, §2 | Redactable |
| 3 | Descripción arquitectónica de la zona | Plano, recintos, geometría verificada | DI-A01 a DI-A12 | Parcial: sin dimensiones verificadas |
| 4 | Criterios de diseño | Clima exterior, condiciones interiores, RAV | DI-B, DI-C, DI-E | Bloqueado: BLK-11, BLK-12, BLK-18 |
| 5 | Envolvente y datos constructivos | Muros, techo, vanos, particiones | DI-D | Bloqueado: BLK-09, BLK-10 |
| 6 | Carga sensible y latente | Método, tabla de entradas, componentes (techo, pared, vidrio, solar, personas, alumbrado, equipos, ventilación, infiltración, particiones, ganancias de ducto y ventilador), latente | DI-A a DI-E | Solo estructura; resultados pendientes |
| 7 | Psicrometría y caudal de impulsión | Estados, SHR, ΔT, caudal | DI-B, DI-F | Solo estructura; resultados pendientes |
| 8 | Ventilación y extracción | Aire exterior, extracción, transferencia, presiones | DI-E, DI-F04 | Solo estructura; resultados pendientes |
| 9 | Ductos y presión estática | Rutas, dimensionamiento, accesorios, presión | DI-G01, DI-G02, DI-G05 | Solo estructura; resultados pendientes |
| 10 | Terminales | Número, caudal por terminal, selección desde tablas publicadas | DI-G03, DI-G04 | Solo estructura; resultados pendientes |
| 11 | UMA y planta | Arquitectura del sistema, lista corta documental, selección con salida del fabricante | DI-H | Solo estructura; resultados pendientes |
| 12 | Control y operación | Estrategia, setback, ventilación a demanda | DI-C03, DI-H05 | Parcial |
| 13 | Verificación cruzada | Resultado de la cadena de §8.2 con sus pruebas | §8 | Solo estructura |
| 14 | Conclusiones y limitaciones | Alcance real de la carga, supuestos explícitos, pendientes | Todo | Al final |
| A | Registro de entradas de diseño | §7, versión final | §7 | Redactable (vivo) |
| B | Bitácora de decisiones | CSV con IDs `DEC-` | CSV compañero | Redactable (vivo) |
| C | Evidencias y huellas | Informes de auxiliares, plano, hashes | §1 | Redactable |
| D | Planos y cortes | Plano de planta, cortes, matriz de adyacencia | BLK-02, BLK-03, BLK-07 | Bloqueado |
| E | Catálogos y matrices | Matrices de UMA y difusores, vacíos de selección | Informe de catálogos | Redactable como referencia |
| F | Auditoría del libro de cálculo | AUDIT, QA, pruebas T-01 a T-19 | Informes del Excel | Redactable |

---

## 12. Límites y verificación de entrega

**Qué se hizo.** Revisión de alcance con los informes de los auxiliares; huellas SHA-256 de cuatro archivos; lectura de la cabecera del DXF; inspección visual del plano; recálculo de la presión a 16 m y de las sumas de u². Dos entregables nuevos.

**Qué no se hizo.** No se calculó carga, caudal, ducto, terminal ni UMA. No se midió en píxeles. No se abrió el DWG ni el libro maestro para extraer datos. No se re-verificaron contra sus fuentes primarias el RAV, ETESA ni los catálogos. No se modificó ningún archivo de los auxiliares.

**Dependencia de los informes.** Cada afirmación sobre geometría, clima, normativa, catálogos y estado del libro proviene de un informe citado; si un informe cambia, la fila correspondiente de §7 y la decisión asociada del CSV se reabren.

**Verificación de entrega (a ejecutar en el repositorio).**

```
ls -l 05_AUDITS/CLAUDE/
git status --short
```

Se esperan dos archivos nuevos: `ZONE_SCOPE_AND_DESIGN_INPUT_REGISTER_SECOND_FLOOR_REV00.md` y `ENGINEERING_DECISIONS_LOG_SECOND_FLOOR_REV00.csv`. Los originales (`ACC_José_Peñalba.dwg`, `ACR_Jose_Penalba_REV00.dxf` y el libro maestro) no deben aparecer como modificados.
