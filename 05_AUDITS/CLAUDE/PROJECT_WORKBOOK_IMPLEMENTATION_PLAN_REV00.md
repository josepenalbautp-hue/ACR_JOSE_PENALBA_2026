# PROJECT_WORKBOOK_IMPLEMENTATION_PLAN_REV00 — Cómo crear `SECOND_FLOOR_WORKING` sin tocar el maestro

| Campo | Valor |
|---|---|
| Fecha | 2026-12-06 |
| Documento hermano | `AUDIT_EXCEL_MASTER_REV00.md` (IDs `AUD-xx`) y `EXCEL_FORMULA_MAP_REV00.csv` |
| Maestro | `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx`, SHA-256 `b09070b9e3a019084454cbaa3c6346d84446edab80aa54e7d5adcab4d8ac45cd` |
| Estado | **REV00 — propuesta.** Este documento no crea ni modifica ningún libro. |

## 0. Reglas que gobiernan el plan

1. **El maestro no se abre para editar, no se renombra y no se sobrescribe.** Todo trabajo ocurre en copias.
2. **No se inventan valores de ingeniería.** Una celda sin fuente queda vacía y marcada `NO_DATA`.
3. **No se calcula la carga del segundo piso sin un inventario real de entradas** (sección 5). Hasta entonces el libro de trabajo solo tiene estructura, fórmulas y pruebas.
4. **Ninguna fila es `READY` sin referencia de evidencia** (documento, página o plano, fecha, revisor).
5. **Una prueba de ejemplo PASS reproduce un caso del libro; no certifica un dataset** (auditoría §9).
6. **El libro de trabajo no hereda defectos conocidos.** Por eso no se deriva del maestro actual sino de una candidata corregida (sección 2).

## 1. Estrategia de tres archivos

```
Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx          ← intacto, solo lectura
        │  copia byte a byte + hash
        ▼
Commercial_Cooling_Load_Automation_Chapter6_MASTER_REV01_CANDIDATE.xlsx   ← correcciones AUD-01…AUD-07 + pruebas
        │  copia + limpieza de ejemplo + inventario
        ▼
Commercial_Cooling_Load_Automation_SECOND_FLOOR_WORKING.xlsx     ← sin valores del ejemplo, listo para capturar
```

- Si se prefiere no tener una candidata, las mismas correcciones se aplican directamente en `SECOND_FLOOR_WORKING`, pero se pierde la posibilidad de proponer un `MASTER REV01` limpio. Se recomienda la candidata.
- Carpeta: una carpeta de trabajo del repositorio distinta de `05_AUDITS/CLAUDE/` (la auditoría no mezcla libros con informes). El nombre exacto lo decide el responsable del repositorio.

## 2. Fase A — Congelar el maestro

1. Calcular y guardar el hash: `sha256sum Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` (debe dar el valor de la cabecera).
2. Marcar el archivo de solo lectura (`chmod a-w` o atributo de solo lectura de Windows).
3. Hacer la copia con un comando que no sobrescriba (`cp -n` / `Copy-Item` sin `-Force`) y verificar que la copia tiene el mismo hash antes de editarla.
4. Registrar en un `MANIFEST` simple: nombre, hash, fecha, origen. La copia candidata recibe un hash nuevo tras cada fase.
5. **Cómo editar sin dañar el libro:** abrir las copias en Excel de escritorio. No re-guardar con librerías que descarten celdas bajo merge o validaciones x14 (la auditoría reprodujo `#VALUE!` en `08!E13` por esa causa, AUD-09).

## 3. Fase B — `MASTER_REV01_CANDIDATE`: correcciones con fórmula esperada

Orden obligatorio: los datos primero (B1–B4), la lógica después (B5–B10), las pruebas al final. Cada paso termina cuando pasa su prueba de la sección 4.

| Paso | Obs. | Celda(s) | Acción | Resultado esperado |
|---|---|---|---|---|
| B1 | AUD-02 | `10_DB_6_4!A18`; `16_DB_6_4_NORMALIZED!A171:A183` | Cambiar `16` por `8` | Claves únicas; existe 8/Jun |
| B2 | AUD-03 | `10!` filas 8, 9, 21, 23, 41, 44 (y 50 tras confirmar) y sus equivalentes en `16` | Corregir cada celda contra la Tabla 6.4 (valores en auditoría §8, AUD-03) | 0 diferencias en el diff contra segunda transcripción |
| B3 | AUD-01 | `04_DB_6_1!A31:M34` y `A600:D695` | Reasignar SC-04-A, SC-05-P, SC-06-P; completar el techo 5 con cielo raso (peso 10, U 0,083, 24 horas leídas de la p. 125); decidir si SC-04-A se elimina (la fuente no da alterno para el techo 4) | 26 selecciones primarias = resumen impreso |
| B4 | AUD-08 | `04_DB_6_1!C208` | 61 → 62 | NC-05-P = fuente |
| B5 | AUD-04 | `01!L34:M45`, `13!B14,B16,K16,K17`, `11!C8,C24,C27` | Guardar con `COUNTIFS` (abajo) | 4 escenarios → `""` + estado |
| B6 | AUD-05 | `01!I27` | `=IF(OR(I28="",I26=""),"",I28-I26/2)`; el valor impreso 83 pasa a un caso de prueba | `I27` sigue a `I28` e `I26` |
| B7 | AUD-13 | `01!N34:N45` | Constantes en celdas nombradas | `TR_BASE_TABLAS = 78`, `TA_BASE_TABLAS = 85`, con cita de fuente |
| B8 | AUD-14 | `01!N34:N45` | f solo en techos | pared con f ≠ 1 sigue usando 1 |
| B9 | AUD-06/07 | `03`, `06`, `08`, `11`, `12`, `14_LISTS!P`, `17!B8` | Estados derivados (abajo); evidencia por fila | Ningún PASS ni READY tecleado |
| B10 | AUD-09, 11 | `08!A11:H11`; `01!B25:B26` | Quitar el merge; borrar validaciones desplazadas | `08!E11` visible; sin listas sobre texto libre |
| B11 | AUD-10 | `05_DB_6_2` filas 5, 20, 31, 37, 45, 50 | Contrastar con la Tabla 6.2 (EN p. 126, ES p. 138) y corregir el dato o el resumen; propagar a `15` | Resumen = recálculo de las 24 horas |
| B12 | AUD-13 | `15`, `16` | Regenerar desde `05`/`10` con un procedimiento reproducible, o sustituir por lookups `INDEX/MATCH` sobre `05`/`10`; agregar una celda de control "15 = 05" y "16 = 10" | Una sola fuente de verdad |

### Fórmulas esperadas

**Lookup de CLTD con guarda (rama techo, `01!L34`):**

```excel
=IF(C34="Roof 6.1/6.4",
   IF(COUNTIFS('04_DB_6_1'!$A$48:$A$911,E34,'04_DB_6_1'!$B$48:$B$911,G34)=1,
      SUMIFS('04_DB_6_1'!$C$48:$C$911,'04_DB_6_1'!$A$48:$A$911,E34,'04_DB_6_1'!$B$48:$B$911,G34),
      ""),
   …rama pared análoga sobre '15_DB_6_2_NORMALIZED'…)
```

**LM con guarda (`01!M34`):** igual, con `COUNTIFS` sobre `'16_DB_6_4_NORMALIZED'!$A:$C` (latitud, grupo de mes, superficie `"HORA"` o `D34`) igual a 1.

**Estado de fila:** `=IF(L34="","INCOMPLETO",IF(COUNTIFS(…)>1,"KEY_DUPLICATED",…))`, con vocabulario cerrado: `NO_DATA`, `INCOMPLETO`, `KEY_NOT_FOUND`, `KEY_DUPLICATED`, `DRAFT`, `VERIFIED`, `READY`.

**DTCEe (conserva 78 y 85, como pide la fuente):**

```excel
=IF(OR(L34="",M34=""),"",
   ((L34+M34)*J34 + (TR_BASE_TABLAS-$I$22) + ($I$27-TA_BASE_TABLAS))
   * IF(C34="Roof 6.1/6.4",K34,1))
```

**Estado de prueba (patrón de `13`, ahora en 06, 08, 11, 12):** `=IF(ABS(Observado-Esperado)<=Tolerancia,"PASS","FAIL")` con `Observado` enlazado a la celda real, no tecleado.

**Compuerta READY:** `=IF(AND(estado_fuente="VERIFIED", evidencia<>"", cobertura_100="SI"),"READY","NO_READY")`.

## 4. Fase C — Pruebas de aceptación de la candidata

| ID | Prueba | Método | Esperado |
|---|---|---|---|
| T-01 | Integridad del maestro | `sha256sum` | Hash de la cabecera |
| T-02 | Claves únicas Tabla 6.4 | `COUNTIFS(lat,mes,superficie)` por fila de `16` | 728 filas, todas = 1 |
| T-03 | Completitud 6.4 | combinaciones lat × mes × superficie | 8 × 7 × 13 = 728 |
| T-04 | 6.4 contra fuente | Segunda transcripción independiente + diff | 0 diferencias en las 56 filas comparadas; lat 24 y 32 incluidas |
| T-05 | 6.1: resumen impreso | `MIN`, `MAX`, `MAX−MIN`, hora de máx desde las 24 horas, para las 26 primarias | = resumen impreso (NC-04-P documentado como excepción de la fuente: horario 66 vs resumen 67) |
| T-06 | 6.1: sin horarios duplicados | Comparar los 24 valores entre primarias | Ningún par idéntico |
| T-07 | 6.1: 100 % horario | Segunda transcripción de las 864 celdas + diff | 0 diferencias |
| T-08 | SC-05-P a 18 h | Lookup | CLTD 57, U 0,083 |
| T-09 | Ejemplo 6.1 (ES) | `13!B14:B18` con t0 = 83 | DTCEe 28; Q = 4 368 con U = 0,13 (impreso ≈ 4 370); 4 300,8 con U = 0,128 |
| T-10 | t0 calculado | `I28 = 95` | `I27 = 86` |
| T-11 | Ejemplo 6.1 (EN) | tR 76, to 95, DR 18 | CLTDc 33; Q ≈ 5 070 |
| T-12 | Ejemplo 6.2 (ES) | `13!K4:K13` | DTCEe 26; Q ≈ 18 300 con U = 0,32 |
| T-13 | Escenarios de cero silencioso | Los 4 del auditoría Anexo C | `""` + estado explícito; `P` nunca negativo |
| T-14 | PASS vivo | Alterar un dato fuente | El estado pasa a FAIL |
| T-15 | READY con evidencia | `COUNTIFS(estado,"READY",evidencia,"")` | 0 |
| T-16 | Sin merge sobre fórmulas | Buscar merges que cubran celdas con fórmula | 0 |
| T-17 | Sin validaciones sobre texto libre | Revisar `B25:B26` | 0 |
| T-18 | Una sola fuente de verdad | Celdas de control "15 = 05", "16 = 10" | Verdadero |
| T-19 | Reproducción de los 3 estados de latitud | 8/Jun, 16/Jun, 40/Jul | −2, 0, +1 (HORA) |

Criterio de cierre de la candidata: T-01 a T-19 en verde, con fecha, revisor y hash del libro en `22_EVIDENCE_LOG`.

## 5. Fase D — `SECOND_FLOOR_WORKING`: derivación y limpieza

Se parte de la candidata ya aprobada (T-01 a T-19).

### 5.1 Qué se borra, qué se conserva

| Hoja / rango | Acción |
|---|---|
| `01!B22:B24` (proyecto, ubicación, recinto de ejemplo) | Borrar; poner `[POR DEFINIR]` |
| `01!I22:I30` (tR, DR, t0, BS, BH, W de Washington) | Borrar. `I27` vuelve a fórmula; `I22`, `I26`, `I28`, `I29`, `I30` quedan vacías hasta tener fuente |
| `01!B27:B29` (latitud, mes, hora de diseño del ejemplo) | Borrar |
| `01!C34:K34` (fila de cubierta de 1 200 ft²) | Borrar |
| `01!B35:K45` | Verificar que estén vacías |
| `01!Q34:Q45` (latente tecleado en 0) | Reemplazar por celdas vacías (el módulo latente no existe) |
| `01!B25:B26` (responsables) | Conservar solo si el responsable lo confirma |
| `01!F3:H9`, `A3:D16` (bloque heredado) | Eliminar o convertir en referencias a `01!B22:I30` |
| `02_COMMERCIAL_FORM` | Limpiar y dejar enlazado solo al resumen real |
| `17_DASHBOARD!B8` ("11 passed") | Borrar |
| `03_TABLE_INDEX` | Conservar con los estados reales de la candidata |
| `04`, `05`, `09`, `10`, `14`, `15`, `16`, `20` | Conservar sin tocar |
| `06`, `08`, `11`, `12`, `13`, `18`, `19` | Conservar como **banco de referencia**: encabezado "EJEMPLOS — no alimentan el proyecto". Ya es así por construcción (las fórmulas de `01`, `02` y `17` no leen estas hojas; verificado en el mapa de fórmulas) |

### 5.2 Hojas nuevas

- `21_INPUT_INVENTORY` — el inventario real (sección 6). Es la única puerta de entrada de elementos al cálculo.
- `22_EVIDENCE_LOG` — una fila por evidencia: documento, página o plano, fecha, quién la revisó, hash del libro en ese momento.
- `23_PROJECT_DESIGN_CONDITIONS` — condiciones de diseño con **fuente nombrada** para cada valor (sección 7).
- `24_CHECKS` — resumen de las pruebas T-01 a T-19 y de los controles "15 = 05" y "16 = 10".

### 5.3 Protección

Proteger todas las hojas (sin contraseña, o con contraseña guardada por el responsable). Desbloquear solo `21_INPUT_INVENTORY` (columnas de entrada), `23_PROJECT_DESIGN_CONDITIONS` (valores y fuente) y las celdas de entrada de `01`. Mantener bloqueadas todas las fórmulas, `04`, `05`, `09`, `10`, `14`, `15`, `16`.

## 6. Inventario de entradas (condición previa al cálculo)

Columnas mínimas de `21_INPUT_INVENTORY` (todas validadas, sin defaults ocultos):

| Columna | Contenido | Validación |
|---|---|---|
| ID de elemento | Único, p. ej. `L2-CUB-01` | Sin duplicados |
| Recinto / zona | Nombre del espacio | Lista de recintos |
| Tipo | techo / pared / (vidrio, partición: cuando existan sus módulos) | Lista cerrada |
| Orientación | N, NE, E, SE, S, SW, W, NW | Lista (8 valores) |
| Área bruta, aberturas, **área neta** (ft²) | Del plano o levantamiento | Número > 0; neta = bruta − aberturas |
| Construcción | `WBxx-xx` (pared) o `NC/SC-xx-P/A` (techo) | Lista de `14_LISTS` |
| Color K, ventilación f | Con la nota de fuente | K = 1,0 por defecto (lo que recomienda la fuente ES); otros valores solo con cita; f solo techos (0,75 o 1,0) |
| Evidencia | Documento + página/plano | Obligatoria |
| Revisó / fecha | | Obligatoria |
| Estado | `NO_DATA`, `DRAFT`, `VERIFIED`, `READY` | `READY` solo con evidencia |

Una fila sin evidencia nunca llega a `01` ni suma al resumen. Los valores estimados se capturan como `DRAFT` con la nota "estimado", y no cuentan para ningún total.

## 7. Condiciones de diseño del proyecto

`23_PROJECT_DESIGN_CONDITIONS` debe contener, cada una con su fuente: temperatura interior de diseño (tR), temperatura exterior de diseño de BS y de BH, rango diario (DR), mes y hora de diseño, y latitud (banda de la Tabla 6.4).

- Ninguno de estos valores sale de la demostración (Washington, 91 °F, 18 °F, etc.). Para el proyecto en Panamá deben venir de una fuente verificable que defina el proyecto; el libro actual no tiene la tabla de condiciones de diseño (`design_conditions` está `PENDING` y los apéndices A.6 y A.9 que usan los ejemplos no están capturados).
- La Tabla 6.4 solo ofrece bandas de 0, 8, 16, … °N. Si la ubicación cae cerca de 9 °N, la banda de 8 °N es la candidata; esa elección (banda más cercana o interpolación) se registra como una **decisión explícita con firma**, no se asume.
- `t0 = to − DR/2` se calcula, no se teclea.

## 8. Alcance honesto de lo que el libro puede entregar

Hoy el libro calcula solo **conducción por techo y por pared** (auditoría §10). Aunque el inventario esté completo, el resultado de `SECOND_FLOOR_WORKING` será una **carga parcial de conducción**, rotulada así en el resumen, hasta que existan y se verifiquen los módulos de vidrio, solar, personas, alumbrado, equipo, ventilación, infiltración y particiones. El resumen debe decir "PARCIAL — conducción por techo y pared" y no "carga del edificio".

## 9. Compuertas y orden de ejecución

| Compuerta | Condición para pasar | Entregable |
|---|---|---|
| G0 | Hash del maestro registrado; copias creadas | `MANIFEST` |
| G1 | Datos corregidos (B1–B4, B11) y T-02 a T-08 en verde | `REV01_CANDIDATE` v1 |
| G2 | Lógica corregida (B5–B10, B12) y T-09 a T-19 en verde | `REV01_CANDIDATE` v2 |
| G3 | Revisión independiente de las Tablas 6.1 y 6.4 al 100 % (T-04, T-07) | Acta en `22_EVIDENCE_LOG` |
| G4 | `SECOND_FLOOR_WORKING` creada, limpia, protegida; sin cifras de ejemplo | Libro de trabajo vacío |
| G5 | Inventario real y condiciones de diseño con fuente | Libro con datos; cálculo parcial |

Cada compuerta se registra con fecha, revisor y hash del libro.

## 10. Riesgos y decisiones abiertas

1. **Fuente de verdad de las Tablas 6.1 y 6.4.** Los PDF son escaneos; las lecturas visuales de esta auditoría deben confirmarse con la copia del profesor. Mientras tanto, las celdas de baja confianza (`10!` fila 50; lat 24 y 32 no comparadas) quedan `PROVISIONAL`.
2. **Dos ediciones, dos criterios.** La ES trae K y f y llega a 56 °N (manual ASHRAE 1979); la EN no trae K ni f y llega a 48 °N (Handbook 1989). Hay que decidir qué edición manda y dejarlo escrito; hoy el libro mezcla ambas (auditoría §5).
3. **Tablas 6.2 y 6.3 sin contraste con la fuente.** No se debe declarar READY el cálculo de paredes hasta cerrarlo (AUD-10 y verificación 100 %).
4. **El estado `READY` del índice (6.1) debe retirarse en la candidata** hasta pasar G3; el formato condicional de `03` ya define el estado intermedio "Verified with source exceptions".
5. **Suite Python** (`11 passed`): no entregada. Si existe, debe incorporarse como evidencia y ejecutarse contra la candidata; si no, el KPI se elimina.
6. **Merge y validaciones x14:** cualquier herramienta de edición automática debe probarse en una copia (AUD-09).
7. **Alcance:** hasta que existan los demás módulos, ningún número de este libro representa la carga total del segundo piso.

## 11. Verificación de entrega de esta auditoría

Este documento y sus dos hermanos fueron generados fuera del repositorio. Para dejarlos en su destino, copiar a `05_AUDITS/CLAUDE/` y ejecutar:

```
ls -l 05_AUDITS/CLAUDE/
git status --short
```

Se esperan tres archivos nuevos: `AUDIT_EXCEL_MASTER_REV00.md`, `EXCEL_FORMULA_MAP_REV00.csv` y `PROJECT_WORKBOOK_IMPLEMENTATION_PLAN_REV00.md`.
