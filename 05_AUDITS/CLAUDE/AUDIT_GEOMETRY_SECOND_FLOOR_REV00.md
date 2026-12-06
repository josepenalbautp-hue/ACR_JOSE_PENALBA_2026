# AUDIT_GEOMETRY_SECOND_FLOOR_REV00

**Proyecto (según nombres de archivo):** ACR / ACC José Peñalba · **Planta:** SECOND FLOOR · **Fecha de auditoría:** 2026-12-06 · **Auditor:** Claude (auditoría CAD, coordinación HVAC, fase de geometría)

**Alcance respetado:** no se modificó ningún archivo original (SHA‑256 re‑verificado al final: sin cambios); no se dibujó ningún ducto, difusor ni UMA; no se calcularon cargas ni CFM; no se usó ninguna medida de `Aire_Aldo.dwg` (solo se identificó su formato).

**Etiquetas de estado usadas:** `MEASURED` (obtenido de coordenadas/entidades), `READ_FROM_SOURCE` (valor declarado en el archivo), `INFERRED` (deducción razonada, no demostrada), `NOT_VERIFIABLE` (no hay evidencia en los archivos).

---

## 0. Resumen ejecutivo

1. **PDF REV02 y DXF son la misma geometría** (MEASURED): mediana de desfase 0.049 pt (≈0.001 u) tras un ajuste de similitud; el 100 % de los extremos de muros caen a <0.5 pt. El DWG y el DXF tienen contenido idéntico en Model space (9 124 entidades, mismos handles, 0 diferencias de coordenadas).
2. **Las unidades declaradas se contradicen** (READ_FROM_SOURCE): `INSUNITS=1` (pulgadas) y `MEASUREMENT=0`, pero 8 bloques declaran `units=4` (mm) y la geometría es coherente con 1 unidad = 1 m. La unidad métrica es **INFERRED, no verificada**: no existe ninguna cota ni dimensión anotada que la ancle.
3. **No existen polilíneas cerradas de recinto ni rótulos de recinto** en ningún archivo (PDF, DXF, DWG). Los recintos son **INFERRED** a partir de linework; la ocupación de todos queda `UNKNOWN`.
4. Se extrajeron **35 celdas candidatas** (214.54 u² en total), 17 cuerpos de muro excluidos y 187 astillas (<0.5 u², 25.23 u² en conjunto, máx. 0.45 u²) excluidas. Solo **una** celda (R2‑35) depende de un cierre inferido (hueco de 1.775 u en fachada).
5. **Alturas: NOT_VERIFIABLE.** Ninguna entidad del modelo tiene Z, espesor ni elevación distintos de cero. Los cortes muestran un paso de 3.00 u entre pares de líneas tipo losa (INFERRED), que no es una altura de recinto.
6. **Norte: NOT_VERIFIABLE.** No hay símbolo de norte ni datos geográficos; las orientaciones se dan en ejes del dibujo.
7. **Candidatas UMA/ductos:** solo observaciones para coordinación (celdas con símbolo X, la celda de circulación y pares de líneas largas que podrían ser vigas). **Ninguna se declara viable.** No hay ninguna celda cerrada, de uso desconocido y sin aparatos con área > 2.55 u².
8. 19 líneas largas de la capa `DOOR WINDOW` (16 sin contar la fachada) cruzan recintos en pares separados 0.25–0.30 u: **posibles vigas/bandas estructurales; uso NOT_VERIFIABLE; coordinar antes de cualquier ruta**.

---

## 1. Archivos (ítem 1)

| Archivo | Tamaño (bytes) | Formato / versión | SHA‑256 | Metadatos internos | Rol |
|---|---:|---|---|---|---|
| `ACR_Jose_Penalba_REV00.dxf` | 6 333 888 | DXF `AC1032` (AutoCAD 2018+), `$ACADMAINTVER=427`, codepage ANSI_1252 | `fa805ef06e818628bc4ab913a90857b314b9183729b751c7d26d77ca0e9d7b9a` | `$LASTSAVEDBY=josep`; `$TDUPDATE`=2026‑12‑06 18:31:08 | DXF del estudiante (fuente primaria nativa) |
| `ACC_José_Peñalba.dwg` | 1 122 172 | DWG `AC1032` (AutoCAD 2018/2019/2020) | `b47fbbfe0f82de4e1ede8a5935e072aca9b3cbd8674dfb4857fff0adb6006d1e` | `$TDUPDATE`=2026‑12‑03 16:37:09 (leído con LibreDWG 0.13.3) | DWG del estudiante |
| `SECOND_FLOOR_PLAN_REV02.pdf` | 283 257 | PDF 1.7, 1 página A1 (1684×2384 pt, rot. 270), vectorial | `e42b752859b2e792ce1d46d08acc9a5401b0e3b506e23bb4fae75ac69cfad26c` | Título "Model"; creador "AutoCAD 2027"; creado 2026‑12‑04 04:08:06 UTC | Referencia visual |
| `Aire_Aldo.dwg` | 15 032 374 | DWG `AC1032` | `1e225b25dc26895902c5b01fedfe459ee9b6078c86241445c761537dd856becf` | — | Solo identificado; **geometría no leída** (instrucción del usuario) |

**Observaciones (READ_FROM_SOURCE / MEASURED):**

- **DWG ≡ DXF en geometría (MEASURED).** Model space: 9 124 entidades en ambos, 9 124 handles comunes, 0 tipos distintos, 0 diferencias de coordenadas en 6 270 LINEs, mismas 23 capas, 34 bloques con nombre y 2 layouts. Difieren solo metadatos de guardado (`$TDUPDATE`, `$HANDSEED` 8B91 vs 8BAD, `$ACADMAINTVER` 0 vs 427, GUIDs). Por tanto los handles citados en los CSV valen para ambos.
- **Limitación de lectura del DWG:** LibreDWG emitió advertencias (handles no encontrados, clases `TABLESTYLE`/`MATERIAL`/`MLEADERSTYLE` inestables). La equivalencia solo se demuestra para la geometría de Model space; objetos no gráficos del DWG no se validaron de forma independiente.
- **Nombres:** el DWG se llama `ACC_…` y el DXF `ACR_…`; el PDF dice `REV02` y el DXF `REV00`; ningún nombre contiene "2026". Dentro de los archivos no hay texto de proyecto (`$PROJECTNAME` vacío; los únicos MTEXT son rótulos de plano/corte). La identidad del proyecto es **NOT_VERIFIABLE** más allá de los nombres de archivo.
- **Fechas:** `$TDCREATE`=2026‑12‑07 02:39:11 (idéntica en DWG y DXF) es posterior a `$TDUPDATE` y futura respecto a la fecha de auditoría: **no confiable**. El PDF (12‑04 04:08 UTC) cae entre el guardado del DWG (12‑03) y el del DXF (12‑06), pero con huso horario del DWG/DXF desconocido y geometría idéntica, **no se puede atribuir** a cuál de los dos se plotó (NOT_VERIFIABLE).

---

## 2. Unidades (ítem 2)

### 2.1 Variables declaradas (READ_FROM_SOURCE; idénticas en DXF y DWG)

| Variable | Valor | Lectura | Observación |
|---|---|---|---|
| `INSUNITS` | 1 | pulgadas | Contradice la geometría (ver 2.2) |
| `MEASUREMENT` | 0 | imperial | Solo afecta hatch/linetypes por defecto |
| `LUNITS` | 2 | formato decimal | **No indica unidad** |
| `LUPREC` | 4 | 4 decimales | — |
| `DIMLUNIT` | 2 | formato decimal | **No indica unidad** |
| `DIMDEC` / `DIMSCALE` / `DIMLFAC` | 4 / 1.0 / 1.0 | — | Estilo `Standard` únicamente |
| `DIMTXT` / `DIMASZ` / `DIMEXE` | 0.18 / 0.18 / 0.18 | tamaños de texto/flecha en unidades de dibujo | Sin unidad explícita; **no concluyentes** |
| Estilos de cota | solo `Standard` | **0 entidades DIMENSION** en Model space ni en bloques con nombre | No hay cotas que contrastar |
| `block_record.units` | 4 (mm) en 8 bloques; 0 (sin unidad) en el resto | `CAMA`, `MAMPARA`, `REFRI 2P`, `LAV 2P`, `ovalin`, `urinario`, `VV1.0`, `cocina-2` | **Contradice** `INSUNITS` y la geometría |

### 2.2 Escala real de la geometría (MEASURED en unidades de dibujo; lectura métrica INFERRED)

| Elemento | Dimensión medida (u) | Referencia en el propio archivo | Si 1 u = |
|---|---|---|---|
| Bloque `PUERTA 0.90` | hueco entre caras exteriores de jambas = 0.900; hoja (radio del arco) = 0.800 | nombre "0.90" | 1 m → 0.90 m ✔ · 1 in → 23 mm ✘ · 1 mm → 0.9 mm ✘ · 1 ft → 274 mm ✘ |
| `PUERTA 0.80` / `0.70` / `1.00` / `VV1.0` | 0.800 / 0.700 / 1.000 / 1.000 (`VV1.0` ocupa además 1.95 de fondo por sus dos hojas) | nombres | idem |
| Jambas de puertas | espesor de muro asumido por el bloque = 0.150 (0.050 en `P0.6SH`) | — | 1 m → 0.15 m |
| Cuerpos de muro (franjas entre doble línea) | espesor estimado 2A/P: 0.138–0.153 (14 de 17); además 0.2, 0.23 y un valor atípico 0.03 | estimación geométrica | 1 m → ≈0.14–0.15 m |
| Bloques de vehículo (`AUTO 3`, `Mercd1_p`) | 4.507×2.046 y 4.859×1.984 (el Mercedes se inserta con escala 0.9484) | solo fuera de esta planta | 1 m → autos de 4.5–4.9 m ✔ |
| Inodoro `INODORO-FLUX` / cama `CAMA` | 0.389×0.712 / 2.095×2.000 | nombres | 1 m → tallas normales ✔ |
| Peldaños de la escalera (R2‑26) | 9 líneas de 2.40 u con paso uniforme de 0.250 u | — | 1 m → huella 0.25 m |

### 2.3 Evidencia adicional de escala

- **Layout `Projects1200x1100`** (READ_FROM_SOURCE): hoja raster 1200×1100 px, `plot_paper_units=2` (píxeles), escala 1 : 0.0002645833 ⇒ 1 unidad de papel = 3 779.5 px = **1 000 mm** a 96 dpi. Los 11 viewports tienen relación papel/modelo **0.01000** (1:100). Si cada viewport representa realmente 1:100 y el papel está en metros, el modelo también (INFERRED; supone que el viewport fue ajustado a 1:100 de verdad). Los nombres de capa "… 1 100" apuntan a la misma intención de 1:100.
- **PDF REV02** (MEASURED): escala 62.2098 pt/u = 21.946 mm/u, isótropa. No es una escala estándar, por lo que el PDF fue plotado "ajustado a página" y **no prueba la unidad** (no hay barra de escala ni cotas).

### 2.4 Conclusión del ítem 2

| Afirmación | Estado |
|---|---|
| El dibujo declara pulgadas (`INSUNITS=1`) | READ_FROM_SOURCE |
| Los registros de bloque declaran mm en 8 bloques | READ_FROM_SOURCE |
| Los metadatos de unidad son internamente contradictorios | MEASURED |
| 1 unidad de dibujo = 1 metro | **INFERRED** (4 líneas de evidencia coherentes; ninguna es una cota) |
| Dimensión real de cualquier recinto en metros | **NOT_VERIFIABLE** hasta confirmar una dimensión independiente |

> **Regla para fases siguientes:** no escalar ni convertir usando `INSUNITS`. Trabajar en "u" y confirmar la unidad con una dimensión real (luz entre ejes, ancho de una puerta construida o un plano acotado). En los CSV, todas las magnitudes están en **u**.

---

## 3. Dimensiones arquitectónicas conocidas vs. geometría real (ítem 3)

- **No hay dimensiones anotadas** en el PDF, el DXF ni el DWG (0 entidades DIMENSION, 0 textos de cota). El usuario no entregó una lista de dimensiones conocidas. Las únicas "dimensiones conocidas" demostrables son las **nominales incluidas en nombres de bloque** (`PUERTA 0.90`, `0.80`, `0.70`, `1.00`, `VV1.0`, `P0.6SH`), contrastadas con su geometría en la sección 2.2: **coinciden exactamente** (MEASURED vs READ_FROM_SOURCE).
- **Huella de muros de la planta** (MEASURED, capa `WALL 1 100`): x 171.003–186.328, y 18.581–36.783 ⇒ **15.325 × 18.202 u**. Incluyendo marcas de corte A/B: x 168.598–192.413, y 13.906–39.051 (23.814 × 25.145 u).
- **Pendiente para cerrar el ítem:** una dimensión real independiente (por ejemplo, ancho total o luz entre ejes) para anclar la unidad.

---

## 4. Región SECOND FLOOR dentro del Model space

- Model space contiene **todos los niveles lado a lado** (Basement, Ground, First, **Second**, Third, Roof), cortes A‑A y B‑B, y elevaciones Front y West. Rótulos (MTEXT, capa `01-Text 1 100`): "Second Floor Plan" en (174.317, 14.815).
- **Delimitación (INFERRED):** entidades cuyo centro de caja cae en x 166–195, y 5–46 ⇒ **833 entidades** de 9 124. El viewport id 5 del layout (centro 180.112, 25.987; alto 29.1 u) cubre esta ventana.
- Líneas de corte en la ventana (capa `CUT 1 100`): A‑A en y = 33.969 (x 168.598–192.413) y B‑B en x = 172.867 (y 13.906–39.051); coinciden con los ejes A‑A/B‑B del PDF (MEASURED en el ajuste).
- **Capas con entidades en la ventana** (23 capas en el archivo; vacías: Defpoints, gas, agua caliente, agua fría, Layer1, SCI):

| Capa | Entidades (modelo) | Entidades (ventana) | Desglose (ventana) |
|---|---:|---:|---|
| 0.2 | 76 | 5 | INSERT:5 |
| 1 | 80 | 23 | INSERT:23 |
| 2 | 67 | 21 | INSERT:21 |
| 0.1 | 42 | 12 | INSERT:12 |
| DOOR WINDOW 1 100 | 1076 | 154 | LINE:129; LWPOLYLINE:18; ARC:7 |
| FURNITURE F 1 100 | 4526 | 160 | LINE:98; CIRCLE:30; ARC:22; LWPOLYLINE:10 |
| WALL 1 100 | 2264 | 367 | LINE:334; ARC:31; CIRCLE:2 |
| TREE I 1 100 | 122 | 1 | HATCH:1 |
| SEGMENTED 1 100 | 275 | 53 | LINE:50; LWPOLYLINE:3 |
| HATCH F 1 100 | 126 | 22 | HATCH:22 |
| CUT 1 100 | 86 | 14 | HATCH:4; LWPOLYLINE:4; MTEXT:4; LINE:2 |
| 01-Text 1 100 | 10 | 1 | MTEXT:1 |

- **Bloques insertados en la ventana (61 INSERT):** INO-1 ×10, LAV-2 ×10, PUERTA 0.70 ×10, PUERTA 0.90 ×9, CAMA ×5, ARBUS ×4, A$C1E3A252D ×4, P0.601 ×2, CAMA1.5 ×2, PUERTA 0.80 ×2, CAMA1B ×1, silla ×1, urinario ×1. **0 vehículos** (no hay `AUTO 3`/`Mercd1_p` en esta planta). XREF: ninguna. Detalle completo en `LAYER_BLOCK_INVENTORY_SECOND_FLOOR_REV00.csv`.

---

## 5. Recintos candidatos (ítems 4, 5 y 6)

### 5.1 Método (reproducible) y hallazgos de calidad

1. **No existen polilíneas cerradas de recinto.** Los muros son LINE/ARC/CIRCLE de la capa `WALL 1 100` en doble trazo; la poligonización directa no cierra recintos.
2. **Espacio libre:** se calculó el complemento del linework (tolerancia 0.01 u por lado, con restitución del desfase al final) y se tomaron sus componentes conexos interiores. Barreras usadas (599 elementos): FACADE_DW ×3, WALL ×367, DW_SHORT ×135, SEGMENTED ×47, DOOR_CLOSURE ×46, INFERRED_CLOSURE ×1.
   - `WALL`: todos los trazos de la capa de muros.
   - `SEGMENTED`: trazos axiales y polilíneas (cabezales de vano y fachada verde); **se excluyeron 6 líneas diagonales** (símbolos X) para no trocear los huecos. Otras 8 diagonales de `FURNITURE` nunca fueron barreras y solo se usaron para detectar símbolos X (14 en total, todas dentro de celdas).
   - `DOOR_CLOSURE`: 2 segmentos por puerta derivados de la geometría del bloque (23 puertas).
   - `DW_SHORT`: elementos de `DOOR WINDOW` de ≤ 4 u. Las **19 líneas > 4 u se excluyeron** (cruzan recintos; ver 6.3), salvo 3 de fachada.
   - `FACADE_DW`: handles `370A`, `370B`, `2C8B` (líneas continuas de 6.8–18.3 u que siguen la envolvente curva). **Selección manual**, justificada por su trazado.
   - `INFERRED_CLOSURE`: 1 segmento.
3. **Cierre inferido (único):** hueco en la fachada sureste entre el extremo del ARC `2D57` (184.098, 18.939) y el extremo sur de la polilínea `370B` (185.871, 19.035), longitud **1.775 u**, sin ningún trazo dibujado. Afecta solo a **R2‑35**. Si no se acepta el cierre, el área y el perímetro de R2‑35 no son válidos.
4. **Filtro de cuerpos de muro:** componentes con espesor estimado 2A/P < 0.35 u se marcan `WALL_BODY_EXCLUDED` (17). Componentes < 0.5 u² se descartan como astillas (187; ver 5.4).
5. **Control cruzado:** áreas recalculadas con la fórmula del polígono desde los vértices del CSV: 0 discrepancias; todos los anillos cerrados. Revisión visual del conjunto contra el render del DXF y el PDF: no se observaron celdas sin correspondencia aparente (no es una verificación celda por celda).
6. **Geometría de salida:** `vertices_xy` es el anillo exterior simplificado (tolerancia 0.002 u, el último vértice repite el primero). `length_obb`/`width_obb` son las dimensiones del **rectángulo mínimo orientado**; en celdas irregulares (ver `rect_fill_ratio`) no son largo/ancho útiles. Handles de borde por tipo en `boundary_entity_handles` y su peso en `boundary_basis_pct`.

### 5.2 Resumen por clase

| Clase | Celdas | Área total u² |
|---|---:|---:|
| BATH_CANDIDATE | 10 | 21.44 |
| CIRCULATION_CANDIDATE | 1 | 71.51 |
| ENCLOSED_INTERIOR_CANDIDATE | 8 | 77.99 |
| SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 6 | 21.28 |
| STAIR_CANDIDATE | 1 | 12.38 |
| UNKNOWN | 9 | 9.93 |

Los 17 cuerpos de muro excluidos suman 16.75 u². Clases por evidencia: baño = bloques `INO-1`/`LAV-2`/`urinario` dentro (INFERRED); escalera = 9 líneas paralelas de 2.40 u con paso 0.25 u (INFERRED); recinto interior = bloque de cama dentro, **ocupación no asignada** (INFERRED); circulación = celda abierta sin aparatos con 13 vanos de puerta (INFERRED, débil); símbolo X/diagonal = hueco o ducto de uso desconocido (INFERRED); `UNKNOWN` = sin base.

### 5.3 Celdas candidatas (detalle completo en `ROOM_GEOMETRY_SECOND_FLOOR_REV00.csv`)

| ID | Clase (INFERRED salvo UNKNOWN) | Área u² | Largo×Ancho OBB u | Perím. u | Puertas | Fachada ext. u | Contenido (bloques) | Flags |
|---|---|---:|---:|---:|---:|---:|---|---|
| R2-01 | ENCLOSED_INTERIOR_CANDIDATE | 9.21 | 3.88×2.45 | 13.75 | 2 | 6.2 | CAMAx1 | LP(2) NW |
| R2-02 | BATH_CANDIDATE | 1.95 | 1.50×1.30 | 5.60 | 1 | 0.0 | INO-1x1; LAV-2x1 | LP(2) |
| R2-03 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 6.32 | 2.71×2.40 | 10.11 | 0 | 3.0 | — | LP(1) |
| R2-04 | UNKNOWN | 1.04 | 1.30×0.80 | 4.20 | 0 | 0.0 | — | S ND LP(1) |
| R2-05 | ENCLOSED_INTERIOR_CANDIDATE | 11.33 | 4.30×2.70 | 15.17 | 2 | 3.2 | CAMA1.5x1 | LP(3) |
| R2-06 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 0.56 | 0.75×0.75 | 3.00 | 0 | 0.0 | — | S |
| R2-07 | UNKNOWN | 1.32 | 1.65×0.80 | 4.90 | 0 | 0.0 | — | S ND LP(1) |
| R2-08 | BATH_CANDIDATE | 2.19 | 1.67×1.65 | 6.49 | 1 | 2.2 | LAV-2x1; INO-1x1 | LF LP(1) |
| R2-09 | BATH_CANDIDATE | 1.39 | 1.85×0.75 | 5.20 | 0 | 0.0 | INO-1x1; LAV-2x1 | S ND NW |
| R2-10 | UNKNOWN | 0.66 | 0.90×0.75 | 3.18 | 0 | 0.0 | — | S ND NW |
| R2-11 | ENCLOSED_INTERIOR_CANDIDATE | 11.89 | 4.32×3.58 | 15.49 | 1 | 6.9 | CAMAx1 | LF NW |
| R2-12 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 9.84 | 4.10×2.40 | 13.00 | 0 | 0.0 | — | LP(1) NW |
| R2-13 | CIRCULATION_CANDIDATE | 71.51 | 14.88×10.70 | 79.70 | 13 | 11.0 | A$C1E3A252Dx4; sillax1 | LF LP(11) |
| R2-14 | ENCLOSED_INTERIOR_CANDIDATE | 9.06 | 3.30×2.77 | 13.45 | 2 | 0.0 | CAMAx1 | LP(1) |
| R2-15 | BATH_CANDIDATE | 1.59 | 1.50×1.20 | 5.40 | 1 | 0.0 | INO-1x1; LAV-2x1 | LP(2) |
| R2-16 | UNKNOWN | 0.96 | 1.20×0.80 | 4.00 | 0 | 0.0 | — | S ND LP(1) |
| R2-17 | UNKNOWN | 0.96 | 1.20×0.80 | 4.00 | 0 | 0.0 | — | S ND LP(1) |
| R2-18 | BATH_CANDIDATE | 1.80 | 1.50×1.20 | 5.40 | 1 | 0.0 | INO-1x1; LAV-2x1 | LP(1) |
| R2-19 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 1.53 | 2.55×0.60 | 6.30 | 0 | 0.0 | — | LP(2) |
| R2-20 | BATH_CANDIDATE | 1.80 | 1.50×1.20 | 5.40 | 1 | 0.0 | INO-1x1; LAV-2x1 | LP(2) |
| R2-21 | UNKNOWN | 0.96 | 1.20×0.80 | 4.00 | 0 | 0.0 | — | S ND LP(1) |
| R2-22 | BATH_CANDIDATE | 1.80 | 1.50×1.20 | 5.40 | 1 | 0.0 | INO-1x1; LAV-2x1 | LP(1) |
| R2-23 | UNKNOWN | 0.96 | 1.20×0.80 | 4.00 | 0 | 0.0 | — | S ND LP(1) |
| R2-24 | ENCLOSED_INTERIOR_CANDIDATE | 8.31 | 3.24×2.77 | 12.90 | 2 | 3.0 | CAMAx1 | — |
| R2-25 | ENCLOSED_INTERIOR_CANDIDATE | 9.15 | 3.42×2.77 | 13.53 | 2 | 2.7 | CAMAx1 | LP(1) |
| R2-26 | STAIR_CANDIDATE | 12.38 | 5.00×2.50 | 15.00 | 2 | 7.9 | — | LP(1) |
| R2-27 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 2.40 | 1.60×1.50 | 6.20 | 0 | 1.8 | — | — |
| R2-28 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 0.63 | 0.90×0.70 | 3.20 | 0 | 1.1 | — | S LP(1) |
| R2-29 | UNKNOWN | 0.53 | 0.75×0.70 | 2.90 | 1 | 0.0 | — | S |
| R2-30 | BATH_CANDIDATE | 4.38 | 3.65×1.20 | 9.70 | 1 | 2.0 | INO-1x1; LAV-2x1; urinariox1 | LP(2) |
| R2-31 | ENCLOSED_INTERIOR_CANDIDATE | 10.02 | 3.65×2.80 | 14.20 | 2 | 3.6 | CAMA1.5x1 | LP(2) |
| R2-32 | BATH_CANDIDATE | 2.28 | 1.90×1.20 | 6.20 | 1 | 0.0 | INO-1x1; LAV-2x1 | LP(1) |
| R2-33 | UNKNOWN | 2.55 | 2.55×1.00 | 7.10 | 1 | 0.0 | — | LP(1) |
| R2-34 | BATH_CANDIDATE | 2.28 | 1.90×1.20 | 6.20 | 1 | 0.0 | INO-1x1; LAV-2x1 | — |
| R2-35 | ENCLOSED_INTERIOR_CANDIDATE | 9.01 | 3.96×2.57 | 15.41 | 2 | 7.2 | CAMA1Bx1 | INF |

Flags: **S** celda pequeña (<1.5 u²); **ND** sin puerta detectada en el borde (puede ser puerta sin bloque o cierre no coincidente); **LF** relleno de rectángulo <0.80 (forma irregular); **INF** usa el cierre inferido; **LP(n)** cruzada por n líneas largas de `DOOR WINDOW` (posible viga); **NW** más del 40 % del borde proviene de linework que no es muro.

**Rótulos visibles:** ninguno (NOT_VERIFIABLE) para las 35 celdas. **Ocupación:** `UNKNOWN` para todas.

### 5.4 Elementos excluidos

- **17 cuerpos de muro** (`W2‑01…W2‑17`): franjas entre doble línea; espesor estimado entre 0.138 y 0.23 u (sin el valor atípico 0.03). Están en el CSV con `record_type=WALL_BODY_EXCLUDED`.
- **187 astillas** de < 0.5 u² (suma 25.23 u², máx. 0.45 u²): huecos entre trazos, jambas y pilares; no figuran en el CSV.

### 5.5 Separación de áreas (ítem 5)

| Categoría | Resultado |
|---|---|
| Interiores (recintos) | 8 celdas con bloque de cama (R2‑01, 05, 11, 14, 24, 25, 31, 35); 77.99 u² (INFERRED) |
| Circulaciones | 1 celda abierta, R2‑13, 71.51 u² (INFERRED, débil) |
| Baños | 10 celdas (R2‑02, 08, 09, 15, 18, 20, 22, 30, 32, 34); 21.44 u² (INFERRED por aparatos) |
| Escaleras | R2‑26, 12.38 u² (INFERRED) |
| Huecos/ductos con símbolo X | 6 celdas (R2‑03, 06, 12, 19, 27, 28); uso NOT_VERIFIABLE |
| Exteriores, patios | **Ninguno identificado** como celda. Zona exterior = componente libre conectado al borde; sin rótulos ni hatch de patio |
| Estacionamientos | **0** (sin bloques de vehículo en la ventana) |
| UNKNOWN | 9 celdas, 9.93 u² (sección 5.6) |

Fachada exterior por celda (en **ejes del dibujo**, no brújula):

| ID | Clase | Longitud ext. u | Direcciones (longitud u) |
|---|---|---:|---|
| R2-01 | ENCLOSED_INTERIOR_CANDIDATE | 6.2 | -X:3.61; +Y:2.61 |
| R2-03 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 3.0 | +Y:3.0 |
| R2-05 | ENCLOSED_INTERIOR_CANDIDATE | 3.2 | +Y:3.21 |
| R2-08 | BATH_CANDIDATE | 2.2 | +Y:2.23 |
| R2-11 | ENCLOSED_INTERIOR_CANDIDATE | 6.9 | +X:2.92; +Y:2.51; +X+Y:1.51 |
| R2-13 | CIRCULATION_CANDIDATE | 11.0 | -X:7.7; +X:3.3 |
| R2-24 | ENCLOSED_INTERIOR_CANDIDATE | 3.0 | +X:3.02 |
| R2-25 | ENCLOSED_INTERIOR_CANDIDATE | 2.7 | +X:2.71 |
| R2-26 | STAIR_CANDIDATE | 7.9 | -X:5.4; -Y:2.5 |
| R2-27 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 1.8 | -Y:1.22; -X:0.2; +X:0.2; -X-Y:0.1; +X-Y:0.1 |
| R2-28 | SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 1.1 | -Y:1.14 |
| R2-30 | BATH_CANDIDATE | 2.0 | -Y:1.01; +X-Y:0.3; -X-Y:0.3; +X:0.2; -X:0.2 |
| R2-31 | ENCLOSED_INTERIOR_CANDIDATE | 3.6 | -Y:3.63 |
| R2-35 | ENCLOSED_INTERIOR_CANDIDATE | 7.2 | +X:3.8; -Y:3.1; +X-Y:0.3 |

Ventanas: **no hay bloques de ventana**; solo linework de `DOOR WINDOW` junto a la fachada (`window_like_linework_handles` en el CSV), cuyo uso como ventana es NOT_VERIFIABLE. Puertas: 23 bloques (READ_FROM_SOURCE), asignadas a celdas por proximidad en el CSV. Las puertas 30F4, 30BC, 30F1, 3CA3, 3CA4 tocan una sola celda candidata; en su otra cara no hay ninguna celda candidata y **no se determinó** si es el exterior o una celda excluida.

### 5.6 Espacios `UNKNOWN`

| ID | Área u² | OBB u | Ubicación (u) | Puertas | Bloques |
|---|---:|---:|---|---:|---|
| R2-04 | 1.04 | 1.30×0.80 | x 175.50–176.30, y 32.13–33.43 | 0 | — |
| R2-07 | 1.32 | 1.65×0.80 | x 179.30–180.10, y 32.13–33.78 | 0 | — |
| R2-10 | 0.66 | 0.90×0.75 | x 180.20–180.95, y 34.38–35.28 | 0 | — |
| R2-16 | 0.96 | 1.20×0.80 | x 179.90–181.10, y 26.23–27.03 | 0 | — |
| R2-17 | 0.96 | 1.20×0.80 | x 179.90–181.10, y 27.93–28.73 | 0 | — |
| R2-21 | 0.96 | 1.20×0.80 | x 181.25–182.45, y 26.23–27.03 | 0 | — |
| R2-23 | 0.96 | 1.20×0.80 | x 181.25–182.45, y 27.93–28.73 | 0 | — |
| R2-29 | 0.53 | 0.75×0.70 | x 175.60–176.30, y 20.38–21.13 | 1 | — |
| R2-33 | 2.55 | 2.55×1.00 | x 180.75–183.30, y 21.83–22.83 | 1 | — |

### 5.7 Altura, orientación y norte

- **Altura (`height_u`):** vacía y `NOT_VERIFIABLE` en todas las filas. 0 entidades del modelo tienen Z, thickness o elevación ≠ 0; los atributos 3D no existen. Los cortes A‑A/B‑B (WALL, `SECTION_LEVEL_LINE` en el inventario) muestran **6 pares de líneas horizontales** (y = 59.08/59.38 … 74.08/74.38) con **paso 3.00 u y separación 0.30 u**: lectura "losa" **INFERRED**; qué par corresponde al SECOND FLOOR es NOT_VERIFIABLE (sin cotas de nivel). Esto **no** es altura libre, de cielo raso ni de viga.
- **Orientación:** `obb_long_axis_deg_from_dwg_X` es el ángulo del eje largo respecto a +X del dibujo. Sin símbolo de norte ni `GEODATA`: **norte NOT_VERIFIABLE**.

---

## 6. Zonas candidatas para UMA / cuarto de máquinas y rutas (ítem 7)

> **Ninguna se declara viable.** Falta coordinar alturas libres, vigas, cielo raso, mantenimiento, continuidad vertical y salida/entrada de aire.

### 6.1 Hechos geométricos (MEASURED en u)

- **No hay ninguna celda cerrada, de uso desconocido y sin aparatos con área > 2.55 u²** en esta planta; las celdas grandes son recintos con cama, la escalera, la circulación y los huecos con símbolo X. **No se demuestra un cuarto de máquinas dedicado en este nivel.**

### 6.2 Candidatas para revisión

| ID | Área u² | OBB u | Ubicación (u) | Fachada ext. u | Base de la clase |
|---|---:|---:|---|---:|---|
| R2-03 | 6.32 | 2.71×2.40 | x 173.90–176.30, y 33.58–36.29 | 3.0 | 3 corner-to-corner diagonal line(s) (handles 2CB6,2DE5,2DE6); no fixtures |
| R2-06 | 0.56 | 0.75×0.75 | x 179.30–180.05, y 33.93–34.68 | 0.0 | 2 corner-to-corner diagonal line(s) (handles 2E02,2E03); no fixtures |
| R2-12 | 9.84 | 4.10×2.40 | x 173.90–176.30, y 26.23–30.33 | 0.0 | 2 corner-to-corner diagonal line(s) (handles 2DB3,2DB4); no fixtures |
| R2-19 | 1.53 | 2.55×0.60 | x 179.90–182.45, y 27.18–27.78 | 0.0 | 4 corner-to-corner diagonal line(s) (handles 2D18,2D19,4BE7,4BE8); no fixtures |
| R2-27 | 2.40 | 1.60×1.50 | x 173.90–175.40, y 19.48–21.08 | 1.8 | 1 corner-to-corner diagonal line(s) (handles 2CC4); no fixtures |
| R2-28 | 0.63 | 0.90×0.70 | x 175.60–176.30, y 19.38–20.28 | 1.1 | 2 corner-to-corner diagonal line(s) (handles 3369,336A); no fixtures |
| R2‑13 | 71.51 | 14.88×10.70 (irregular, relleno 0.449) | x 171.15–186.03, y 21.28–31.98 | 11.0 | celda abierta con 13 vanos de puerta; ruta horizontal candidata |

Estado de cada una: **símbolo X/diagonal ⇒ uso (ducto, vacío, ascensor u otro) NOT_VERIFIABLE; continuidad vertical entre niveles NOT_VERIFIED** (no se comparó con otros niveles).

### 6.3 Líneas largas de `DOOR WINDOW` (posibles vigas / bandas estructurales; uso NOT_VERIFIABLE)

| Handle | Tipo | Inicio (x, y) | Fin (x, y) | Largo u | Celdas que cruza (u dentro) |
|---|---|---|---|---:|---|
| 3FB6 | LINE horizontal | 173.903, 24.477 | 178.453,24.477 | 4.550 | R2-13(4.5) |
| 2CD7 | LINE horizontal | 175.603, 19.477 | 180.353,19.477 | 4.750 | R2-28(0.7);R2-30(1.2);R2-31(2.5) |
| 2DE7 | LINE oblique/curved | 176.453, 36.143 | 180.568,36.344 | 4.120 | R2-05(2.7);R2-08(1.3) |
| 2CCC | LINE horizontal | 180.253, 24.777 | 173.903,24.777 | 6.350 | R2-13(5.8);R2-15(0.3) |
| 2CCE | LINE horizontal | 180.253, 32.277 | 171.603,32.277 | 8.650 | R2-01(2.0);R2-02(1.5);R2-04(0.8);R2-05(2.5);R2-07(0.8) |
| 2CD1 | LINE horizontal | 181.253, 24.777 | 185.723,24.777 | 4.470 | R2-20(1.2);R2-25(3.1) |
| 405C | LINE vertical | 171.303, 24.977 | 171.303,31.877 | 6.900 | R2-13(6.9) |
| 405A | LINE vertical | 171.303, 20.177 | 171.303,24.377 | 4.200 | R2-26(4.2) |
| 4018 | LINE vertical | 173.653, 24.877 | 173.653,36.006 | 11.129 | R2-01(3.9);R2-13(7.1) |
| 4017 | LINE vertical | 173.903, 24.877 | 173.903,36.018 | 11.141 | R2-02(1.3);R2-03(2.4);R2-12(4.1);R2-13(2.7) |
| 4019 | LINE vertical | 176.303, 19.477 | 176.303,36.136 | 16.659 | R2-13(4.6) |
| 401A | LINE vertical | 176.553, 19.477 | 176.553,36.148 | 16.671 | R2-05(4.0);R2-13(5.9);R2-14(2.8);R2-30(3.3) |
| 3FF7 | LINE vertical | 180.453, 19.577 | 180.453,24.477 | 4.900 | R2-13(1.5);R2-31(3.2) |
| 3FF6 | LINE vertical | 180.753, 19.577 | 180.753,24.477 | 4.900 | R2-13(1.5);R2-32(1.9);R2-33(1.0) |
| 4BE2 | LINE vertical | 180.953, 24.877 | 180.953,31.977 | 7.100 | R2-13(1.5);R2-15(1.2);R2-16(0.8);R2-17(0.8);R2-18(1.5);R2-19(0.6) |
| 4BE1 | LINE vertical | 181.253, 24.877 | 181.253,31.977 | 7.100 | R2-13(1.5);R2-19(0.6);R2-20(1.2);R2-21(0.8);R2-22(1.5);R2-23(0.8) |

Aparecen como **pares paralelos** (x = 173.653/173.903 y 176.303/176.553, separación 0.25 u; x = 180.453/180.753 y 180.953/181.253, separación 0.30 u; y = 24.477/24.777). Recorren hasta 16.7 u y atraviesan recintos, por lo que **no se usaron como muros**. Podrían ser vigas, ejes estructurales o vidrio: **debe confirmarse con estructura antes de definir cualquier ruta**.

### 6.4 Coordinación pendiente antes de declarar viabilidad

Alturas libres y de cielo raso · peralte y posición de vigas · espacio de mantenimiento y acceso · continuidad vertical de los huecos X · ubicación de tomas/descargas en fachada · ruido y vibración · confirmación de la unidad.

---

## 7. Capas, bloques, XREF y layouts (ítem 8)

- **Layouts:** `Model` (9 124 entidades; 833 en la ventana) y `Projects1200x1100` (21 entidades: 11 viewports + 10 polilíneas `Defpoints`).
- **Capas:** 23 (17 con entidades; vacías: Defpoints, gas, agua caliente, agua fría, Layer1, SCI). **Bloques:** 34 con nombre + 2 anónimos. **XREF:** ninguna. **Imágenes/underlays:** ninguna. **DIMENSION:** 0.
- **Textos:** 34 MTEXT en el modelo; 5 en la ventana ("A", "A", "B", "B", "Second Floor Plan"). No hay texto de recinto, ni de cota, ni de proyecto.
- El inventario completo (capas con propiedades y conteos, bloques con extensiones y unidades, 61 inserciones con celda contenedora, viewports, textos, líneas largas, diagonales, niveles de corte, cierre inferido) está en `LAYER_BLOCK_INVENTORY_SECOND_FLOOR_REV00.csv`. Los roles de capa/bloque derivados del nombre son **INFERRED** y se marcan así.

---

## 8. Comparación con el PDF REV02 (ítem 9)

Método: se ajustó una similitud DXF→PDF por mínimos cuadrados sobre extremos de muros y se midió cobertura bidireccional con muestreo de puntos (tolerancia 0.5 pt).

| Medida | Resultado |
|---|---|
| Escala | 62.2098 pt/u (21.946 mm/u), isótropa; ejes intercambiados (el PDF está rotado 270°) |
| Extremos de muros < 0.5 pt | 100 % (mediana 0.049 pt, p95 0.073 pt) |
| Cobertura DXF→PDF | total 97.79 %; `WALL`, `DOOR WINDOW`, `FURNITURE`, `SEGMENTED` = 100 %; bloques 99.74 % |
| Cobertura PDF→DXF | 88.41 % |
| Textos | 5 de 5 coinciden ("A", "A", "B", "B", "Second Floor Plan") |

**Discrepancias y su explicación (todas de representación, ninguna geométrica):**

1. **Patrones de hatch (PDF→DXF 88.41 %):** las 55 178 muestras del PDF sin contraparte lineal caen **al 100 %** dentro de límites de HATCH del DXF (solo 6 muestras fuera). Son patrones de piso (baños, etc.), no geometría faltante.
2. **Línea de corte discontinua (`CUT`, 59.62 %):** el PDF la traza con guiones; el DXF la modela como línea continua con tipo `ACAD_ISO12W100`.
3. **Contornos de hatch** (`HATCH F` 89.24 %, `TREE I` 60.37 %): el PDF rellena con patrón; el DXF conserva solo el contorno.
4. **El PDF no contiene** rótulos de recinto, cotas, barra de escala ni símbolo de norte; **el DXF tampoco**. No hay discrepancia, pero tampoco hay nada que contrastar.
5. **Líneas finas diagonales largas** fuera de la huella (capa `FURNITURE F 1 100`, p. ej. `2CE6`, `33C0`–`33C3`, `2CB5`): se plotan en el PDF y existen en el DXF. Su significado (voladizo, cubierta, referencia) es NOT_VERIFIABLE; **no son recintos**.
6. **Revisión/fechas:** el PDF es "REV02", el DXF "REV00" y el DWG no declara revisión; la geometría es idéntica en los tres. No se puede concluir qué revisión corresponde a qué archivo (NOT_VERIFIABLE).
7. El PDF contiene solo esta planta; los demás niveles, cortes y elevaciones del DXF no están en el PDF (esperado).

---

## 9. Matriz de estados (ítem 10)

| Dato | MEASURED | READ_FROM_SOURCE | INFERRED | NOT_VERIFIABLE |
|---|---|---|---|---|
| Formato/versión de archivos | | AC1032, PDF 1.7 | | |
| Equivalencia DWG≡DXF (geometría) | 9 124 entidades, 0 diferencias | | | Objetos no gráficos del DWG |
| Unidad de dibujo | Contradicción de metadatos | `INSUNITS=1`; `units=4` en 8 bloques | 1 u = 1 m | Dimensión real en metros |
| Cotas / dimensiones anotadas | 0 DIMENSION | | | Cualquier dimensión "conocida" externa |
| Coordenadas de celdas, áreas, perímetros (en u) | Sí (desde linework) | | La delimitación del recinto | Dimensión real |
| Clase de recinto | | | Por bloques/símbolos | Ocupación (`UNKNOWN` en todos) |
| Rótulos de recinto | 0 en el archivo | | | Nombre/uso |
| Puertas | 23 bloques; anchos | Nombre del bloque | Cierre del vano | — |
| Ventanas | | | | Todas (sin bloques ni rótulos) |
| Alturas | 0 Z/espesor; paso 3.00 u en corte | | "losa" | Alturas libres, cielo raso, vigas |
| Norte | | | | Sí |
| Pares de líneas largas | Coordenadas | | | Si son vigas |
| Viabilidad UMA/ductos | | | | Sí (no declarada) |
| PDF vs DXF | Ajuste 0.049 pt; cobertura | Textos | | Qué revisión plotó el PDF |

---

## 10. Limitaciones, riesgos y preguntas abiertas

**Limitaciones**

- Los recintos son una **reconstrucción por linework**; no hay polilíneas de recinto en el CAD. Un recinto "cerrado" lo está por los trazos tomados como barrera (ver `boundary_basis_pct`), no por un objeto de recinto.
- Seleccionar `FACADE_DW` (3 handles) y excluir las 19 líneas largas fue una **decisión del auditor**; cambiarla altera celdas de borde.
- Las áreas están en **u²** (1 u = 1 m **INFERRED**).
- El DWG se leyó con LibreDWG; se validó solo la geometría de Model space.
- La ventana se seleccionó por el centro de caja de cada entidad; una entidad muy larga con centro fuera de la ventana podría haberse omitido (no se verificó de forma exhaustiva).

**Preguntas abiertas para el usuario**

1. ¿Existe una dimensión real independiente (luz entre ejes, ancho total, plano acotado) para anclar la unidad?
2. ¿Se acepta el cierre inferido de R2‑35 (1.775 u) o se prefiere excluir la celda?
3. ¿Qué representan las líneas largas pareadas de `DOOR WINDOW` (vigas, ejes, vidrio)? Pedir plano estructural.
4. ¿Qué es cada símbolo X (ducto, vacío, ascensor)? ¿Continúan en otros niveles?
5. ¿Cuál es el nombre oficial del archivo (ACR o ACC) y qué revisión (REV00/REV02) es la vigente?

---

## 11. Reproducibilidad

Herramientas: ezdxf 1.4.5 (lectura de DXF), LibreDWG 0.13.3 `dwg2dxf` (DWG→DXF solo en copia de trabajo), shapely 2.x (geometría), PyMuPDF 2.x (vectores del PDF), SciPy (KD‑tree). Parámetros: desfase de espacio libre 0.01 u; tolerancia de aplanado de arcos 0.002 u; cobertura PDF/DXF 0.5 pt; paso de muestreo 0.25 pt; ventana x 166–195, y 5–46; área mínima de celda 0.5 u²; espesor de muro 2A/P < 0.35 u; cierre de puerta con el espesor del propio bloque.
