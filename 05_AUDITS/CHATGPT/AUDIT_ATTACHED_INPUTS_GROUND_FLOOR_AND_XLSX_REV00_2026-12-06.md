> **AVISO DE CORRECCIÓN DE ALCANCE — 2026-12-06:** El estudiante confirma que la planta correcta para el diseño es `SECOND_FLOOR_PLAN_REV02.pdf`. El archivo `GROUND_FLOOR_PLAN_REV02.pdf` fue incluido por error en el RAR y NO es la planta de diseño. Las observaciones arquitectónicas de Ground Floor de este informe quedan anuladas para la entrega. La auditoría del Excel maestro y su identificación de datos de demostración sí se conservan como hallazgos válidos. No reutilizar áreas, recintos ni conclusiones geométricas de Ground Floor.

# AUDITORÍA DE ARCHIVOS ADJUNTOS — GROUND FLOOR + EXCEL MAESTRO

**Proyecto:** ACR José Peñalba 2026  
**Asignatura:** Aire Acondicionado y Refrigeración  
**Responsable:** José Peñalba  
**Fecha:** 2026-12-06  
**Revisión:** REV00  
**Estado:** Inspección preliminar de fuentes; no constituye memoria de cálculo.

## 1. Archivos recibidos y método de inspección

Se recibió `air conditioning and refrigeration.rar` (aprox. 554 KB). El archivo contiene exactamente:

1. `GROUND_FLOOR_PLAN_REV02.pdf` — 370,980 bytes.
2. `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` — 313,309 bytes.

Se extrajeron los dos ficheros y se inspeccionaron directamente. El PDF se renderizó y revisó visualmente; su texto se extrajo como apoyo. El Excel se importó con `artifact_tool` para identificar hojas, valores, fórmulas y errores textuales. No se modificó ninguno de los originales.

SHA-256:
- PDF: `ef6a69a72dde9ba9ead9a13bd6e6027165254d3e2689b89b6258fe65c09d9051`
- XLSX: `b09070b9e3a019084454cbaa3c6346d84446edab80aa54e7d5adcab4d8ac45cd`

## 2. Auditoría del plano GROUND FLOOR

### 2.1 Metadatos observados

- PDF de una sola página.
- Tamaño de página: A1, 1684 × 2384 pt, rotación 270°.
- Creado por AutoCAD 2027 en inglés.
- El texto extraído solo identifica `Ground Floor Plan` y los marcadores de sección A-A y B-B.
- No se obtuvieron de la extracción de texto nombres de recintos, cotas dimensionales ni una escala gráfica legible.

### 2.2 Lectura visual preliminar

Se reconocen visualmente:
- Un espacio interior central amplio y aparentemente abierto.
- Un núcleo sanitario en el extremo superior izquierdo.
- Un núcleo de escaleras en el extremo inferior izquierdo.
- Otros espacios interiores abiertos o de uso todavía no identificado.
- Elementos arquitectónicos exteriores en el costado derecho.
- Cuatro plazas/vehículos representados en el sector exterior inferior.

Esta lectura es **visual y provisional**. El PDF no proporciona evidencia suficiente para asignar uso, ocupación, densidad de personas, horario, cargas de equipos ni condiciones de acondicionamiento a esos espacios.

### 2.3 Limitaciones relevantes

1. No calcular áreas a partir de píxeles o del tamaño de la hoja. La escala de ploteo del viewport no está confirmada.
2. No interpretar el área central como lobby, salón, comercio o restaurante sin evidencia del programa arquitectónico.
3. No incluir automáticamente baños, escaleras, estacionamientos, áreas exteriores ni pasillos dentro de la zona acondicionada.
4. El marcador A-A/B-B no identifica por sí mismo el norte del plano.
5. La ubicación municipal del edificio no aparece en el texto extraído.
6. La geometría, unidades, capas, bloques, polilíneas cerradas, dimensiones y dependencias XREF requieren contraste con el DWG/DXF.

### 2.4 Entrada CAD requerida para completar el inventario

Archivos versionados en el repositorio:
- `00_ORIGINALES_NO_MODIFICAR/ACC José Peñalba.dwg`
- `02_EXPORTACIONES/DXF/ACR_Jose_Penalba_REV00.dxf`

El PDF sirve para comprobación visual, pero el inventario métrico/imperial debe derivarse de la geometría CAD y de dimensiones arquitectónicas cotejadas. La información de `DIST=18.0000` que se había compartido anteriormente no se puede asociar a un tramo concreto de este PDF ni establece por sí sola si la unidad es m, ft o in.

## 3. Auditoría del Excel maestro

### 3.1 Estructura

Se identificaron 21 hojas:
`00_README`, `01_PROJECT_INPUTS`, `02_COMMERCIAL_FORM`, `03_TABLE_INDEX`, `04_DB_6_1`, `05_DB_6_2`, `06_VALIDATION`, `07_CELL_DOCUMENTATION`, `08_STAGE1_6_1`, `09_DB_6_3`, `10_DB_6_4`, `11_EXAMPLES_6_1_6_2`, `12_VALIDATION_6_2_6_4`, `13_AUTO_WALL_ROOF`, `14_LISTS`, `15_DB_6_2_NORMALIZED`, `16_DB_6_4_NORMALIZED`, `17_DASHBOARD`, `18_EXAMPLES_6_3_6_17`, `19_SOLAR_VISUAL` y `20_PENDING_DATA`.

La inspección localizó 195 fórmulas distribuidas por el libro. No se encontró texto coincidente con los errores estándar `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?` o `#N/A` en la búsqueda efectuada. Tampoco se detectaron referencias a libros externos en las fórmulas recuperadas. Esto no sustituye la apertura/recalculación en Excel ni una prueba funcional completa.

### 3.2 Estados de las tablas

El propio registro del libro informa:
- 6.1 — READY.
- 6.2 — PROVISIONAL.
- 6.3 — PROVISIONAL.
- 6.4 — PROVISIONAL.
- 6.8 — RECONCILE.
- 6.5 y posteriores — PENDING en la hoja de cola.

El índice contiene 20 claves canónicas: 1 READY, 3 PROVISIONAL, 1 RECONCILE y 15 PENDING. Las pruebas de ejemplo que aparecen como PASS para ciertos casos de 6.2–6.4 no significan que todas las filas/tablas estén verificadas para uso general. Debe mantenerse separada la reproducción de ejemplos de la validación completa del dataset.

### 3.3 Datos demostrativos que NO pertenecen al proyecto

La zona editable principal conserva datos del ejemplo de desarrollo:
- Project: Commercial Cooling Load Automation.
- Location: Washington, D.C.
- Room/building: Local comercial de prueba.
- Latitude: 40° N.
- Design month: July.
- Design hour: 14.
- Indoor DB/WB/RH: 78 °F / 67 °F / 50 %.
- Outdoor DB/WB: 91 °F / 74 °F.
- Average outdoor DB: 83 °F.

La primera fila activa del registro de cargas es un ejemplo de techo/cubierta de 1,200 ft², selección `SC-09-P`, julio a las 14 h, latitud 40° N, con U = 0.128 Btu/h·ft²·°F, DTCE = 29 °F, LM = 1 °F y DTCEe = 28 °F. El resultado de esa fila es 4,300.8 Btu/h y el resumen muestra 0.3584 TR.

Estos valores son datos demostrativos del libro, no entradas de la planta baja de José Peñalba. No se pueden trasladar a la memoria ni al plano del proyecto.

### 3.4 Cobertura de cálculo

La hoja `02_COMMERCIAL_FORM` incluye secciones para conducción, solar a través de vidrio, ganancias internas/aire y resumen. Sin embargo, numerosas filas de vidrio, paredes, ocupantes, equipos, ventilación e infiltración no tienen entradas de proyecto. El resumen enlaza los 4,300.8 Btu/h del ejemplo, mientras que la carga del serpentín aparece como PENDING.

Por lo tanto, el libro representa una base de automatización por etapas, principalmente para la conducción de cubiertas y paredes. Todavía no se ha demostrado que calcule la carga integral de un recinto comercial/hotelero de este proyecto.

### 3.5 Fórmulas y constantes de referencia

Se observaron fórmulas de lookup y conducción en `01_PROJECT_INPUTS`, `08_STAGE1_6_1` y `13_AUTO_WALL_ROOF`. Algunas utilizan las referencias 78 °F y 85 °F en la corrección CLTD/DTCEe. No deben eliminarse ni reemplazarse como si fueran automáticamente errores: hay que comprobar la ecuación de corrección y la tabla original de Pita, y distinguir temperaturas de referencia del método de las condiciones reales del recinto.

La auditoría independiente de Copilot/Claude debe verificar especialmente:
- Que el selector de mes se traduzca correctamente a la clave canónica de la tabla 6.4.
- Que la temperatura exterior media usada en la corrección corresponda a la variable requerida por la fuente y no se confunda con la DB pico.
- Que la pared recupere el grupo de construcción correcto de la tabla 6.3 y la orientación/hora correcta de la 6.2.
- Que las áreas sean netas cuando la ecuación exija área neta y que no se dupliquen huecos.
- Que los valores fuente y sus estados READY/PROVISIONAL/PENDING estén visibles en cada cálculo.

## 4. Consecuencias para el diseño de esta entrega

No hay aún base suficiente para declarar una carga de enfriamiento. Antes se requiere:
1. Inventario de recintos y áreas desde el DWG/DXF.
2. Definición de una zona térmica y su uso real.
3. Orientación, envolvente, cubierta y superficies expuestas.
4. Ventanas: dimensiones, tipo, SHGC/U y sombreado.
5. Ocupación, horario, iluminación y equipos.
6. Ubicación real del edificio y condición climática de diseño respaldada por RAV/ETESA.
7. Caudales de ventilación exterior de acuerdo con el uso de cada recinto.
8. Selección de la condición interior de diseño aplicable al proyecto.
9. Parámetros psicrométricos consistentes con la presión/altitud del lugar.

## 5. Catálogos: alcance de la revisión

Catálogos de manejadoras localizados y que deben evaluarse:
- `CATALOGO-Unidad-manejadora-de-aire-CLCA-SVX01-EM-10062023.pdf`
- `Catalogo-MANEJADORAS DE AIRE GENERAL.pdf`
- `UMA CARRIER.pdf`

Catálogos de terminales:
- `Catalgo_rejillas.pdf`
- `Catalogo-comercial-rejillas-difusores-HVAC-2025.pdf`

Documentos YORK localizados:
- `york-chiller-brosur-ve-katalogu.pdf`
- `Model YMC2 Mod B Magnetic Bearing Centrifugal Liquid Chillers Engineering Guide (Form 160.84-EG1).pdf`

Los dos últimos están identificados como material de chillers; no se deben usar como fuente de selección de una manejadora de aire. La preferencia del profesor por YORK es un criterio a considerar, no una justificación para seleccionar un equipo que no sea del tipo solicitado. La selección final puede proceder de otro catálogo de clase si satisface técnicamente la carga, el caudal, ESP, serpentín, ventilación y espacio disponible.

## 6. Avance global — corregido tras el cambio de planta

Se conserva la ponderación anterior de 100 puntos:
- Organización del repositorio, alcance y control de versiones: 10 %.
- Inspección preliminar de fuentes PDF/XLSX: 10 %.
- Auditoría geométrica CAD e inventario de recintos: 10 %.
- Cálculo de carga: 25 %.
- Análisis psicrométrico: 10 %.
- Trazado/dimensionamiento de ductos: 15 %.
- Selección de difusores: 8 %.
- Selección de UMA: 7 %.
- Coordinación CAD, PDF y QA final: 5 %.

Estado:
- Organización y control documental: 100 % de la etapa = 10 puntos.
- Inspección preliminar de fuentes PDF/XLSX: 10 % de la etapa = 1 punto. Se conserva únicamente el reconocimiento preliminar del Excel maestro: hojas, datos demostrativos y estados de tablas. No equivale a auditoría de fórmulas terminada.
- Inspección del PDF GROUND FLOOR: 0 puntos para el diseño porque era el plano equivocado.
- Inspección de SECOND FLOOR y auditoría geométrica CAD: 0 puntos hasta revisar visualmente la fuente correcta y contrastar DWG/DXF.
- Cálculo, psicrometría, ductos, difusores, UMA y PDF final: 0 puntos.

**Avance global vigente: 11 %.** Se reduce desde 12 % porque la inspección visual de GROUND FLOOR no aplica al alcance correcto. La auditoría preliminar del Excel se conserva parcialmente porque ese mismo workbook será utilizado para SECOND FLOOR.

## 7. Próximo hito

Cerrar el inventario arquitectónico desde el DWG/DXF, confirmar uso y límites de la zona y completar la auditoría del libro maestro. No iniciar carga definitiva a partir de la fila de demostración de 1,200 ft² ni de los datos climáticos de Washington, D.C.
