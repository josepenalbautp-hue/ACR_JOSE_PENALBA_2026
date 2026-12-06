# PAQUETE DE PROMPTS MULTI-IA — ACR SECOND FLOOR — REV02

> **AVISO DE VIGENCIA:** esta es la revisión vigente. El alcance anterior GROUND FLOOR de REV01 queda SUPERSEDED por error de selección. Toda inspección, cálculo, trazado y selección de equipo debe referirse exclusivamente a `SECOND_FLOOR_PLAN_REV02.pdf`. El Excel maestro conserva validez como plantilla, pero sus datos demostrativos no son datos del proyecto. Trabajar exclusivamente en la rama `main`.

**Proyecto:** ACR José Peñalba 2026  
**Entrega Teams:** un único PDF con carga de enfriamiento, análisis psicrométrico, trazado de ductos y difusores a escala y selección de una manejadora de aire para una zona.  
**Fecha límite indicada por Teams:** 6 de diciembre de 2026, 23:59, hora de Panamá.  
**Rama única:** `main`. No crear ni utilizar ramas adicionales.  
**Unidades de cálculo y CAD:** sistema IP, una vez verificada la unidad real de la geometría: ft, in, °F, Btu/h, CFM, in.w.g.  
**Idioma previsto de los entregables técnicos:** inglés. La comunicación de coordinación puede ser en español.

---

## 0. Instrucciones comunes para todos los agentes

1. No inventar dimensiones, áreas, nombres de recintos, altura de techo, orientación, ocupación, cargas, datos meteorológicos, caudales, tamaños de equipo ni referencias de catálogo.
2. Identificar cada dato como `MEASURED`, `READ_FROM_SOURCE`, `INFERRED`, `ASSUMPTION` o `NOT_VERIFIABLE`.
3. Toda cifra debe incluir unidad, fuente, página/hoja/celda/entidad CAD y método de verificación.
4. El plano de Aldo es exclusivamente una referencia gráfica. No copiar sus dimensiones, caudales, equipos, diámetros, rutas ni cargas.
5. No modificar ni sobrescribir:
   - `00_ORIGINALES_NO_MODIFICAR/ACC José Peñalba.dwg`
   - `02_EXPORTACIONES/DXF/ACR_Jose_Penalba_REV00.dxf`
   - `04_STANDARDS_AND_REGULATIONS/EXCEL/Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx`
6. Cualquier DWG o XLSX de trabajo debe ser una copia REV01/WORKING separada.
7. No asumir que todo SECOND FLOOR es una sola zona térmica. Definir una zona continua y homogénea por uso/condiciones; justificar qué espacios se incluyen y excluyen.
8. Los pasillos, baños, escaleras, estacionamientos y exteriores no se acondicionan automáticamente. Justificar su inclusión o exclusión.
9. El mes abril y la hora 15:00 son la condición temporal indicada por el estudiante; deben contrastarse con la estación ETESA aplicable y las fuentes climáticas. No tomarlos como condición meteorológica demostrada.
10. La distribución de aire proporcional al área `CFM_i = CFM_total × A_i/A_total` es, como máximo, una estimación preliminar cuando las cargas por ft² sean semejantes. El reparto final debe derivarse de la carga sensible de cada recinto y comprobarse con ventilación y balance de aire.
11. La ecuación IP `CFM = Qs/[1.08 × (T_room − T_supply)]` es una aproximación para aire estándar. Usar carga sensible, no carga total; declarar condiciones y corregir por densidad cuando proceda.
12. Diseñar ductos por igual fricción como método inicial, pero verificar velocidades, pérdidas de accesorios, longitud equivalente, ESP de ventilador, ruido y balance.
13. Seleccionar difusores por CFM terminal, patrón, throw, drop, NC, pérdida de presión, cuello y altura de techo. No elegirlos solo por estética.
14. Para UMA comparar capacidad sensible/total, CFM, aire exterior, condiciones del serpentín, ESP, filtros, condensados, alimentación eléctrica, dimensiones y mantenimiento.
15. El libro Excel adjunto contiene datos de demostración de Washington, D.C. y una fila de cubierta de 1,200 ft² que da 4,300.8 Btu/h. **No reutilizar ningún valor demostrativo como dato del proyecto.**
16. Preferencia inicial por YORK no significa obligación. Todos los catálogos facilitados en clase pueden evaluarse, siempre que el modelo elegido sea del tipo correcto y su selección se justifique. Los catálogos YORK YMC2 identificados son de chillers centrífugos, no de manejadoras.
17. No declarar diseño terminado por haber dibujado líneas o por haber generado cálculos una IA. Reconciliar memoria, Excel, CAD, fichas de fabricante y PDF.
18. Dato de sitio confirmado por el estudiante (2026-12-06): el edificio es un **hotel ubicado en la provincia de Los Santos, región de Azuero, Panamá**. No inventar municipio, corregimiento, dirección, coordenadas ni altitud; solicitarlos o dejarlos explícitamente pendientes. En la planta SECOND FLOOR hay camas y aparatos sanitarios visibles, pero los espacios no tienen rótulos de uso: toda clasificación de habitación/baño/circulación derivada de símbolos debe permanecer como candidata hasta confirmación.

---

## 1. Corrección de alcance y archivos disponibles

**ALCANCE VIGENTE: SECOND FLOOR.** El estudiante corrigió una selección equivocada: el RAR previamente adjuntado contenía `GROUND_FLOOR_PLAN_REV02.pdf` y el Excel maestro. El PDF de GROUND FLOOR queda expresamente excluido del diseño HVAC y no debe usarse para medir áreas, seleccionar recintos, calcular cargas, ubicar la UMA ni trazar ductos.

El plano correcto está versionado en el repositorio:
`02_EXPORTACIONES/PDF/SECOND_FLOOR_PLAN_REV02.pdf`

El Excel maestro que venía en el RAR sí es válido como fuente de metodología/automatización, sujeto a su auditoría; sus entradas de ejemplo no son datos del edificio.

**Archivos que debes cargar a cada agente según la matriz:**
- `02_EXPORTACIONES/PDF/SECOND_FLOOR_PLAN_REV02.pdf` — fuente arquitectónica correcta.
- `04_STANDARDS_AND_REGULATIONS/EXCEL/Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` — workbook a auditar, no asumir que está listo.
- El DWG/DXF, manual, RAV, módulos, carta psicrométrica y catálogos solo cuando se indiquen en la matriz siguiente.

El RAR previo no contenía el PDF de SECOND FLOOR, DWG, DXF, manual DOCX, reglamento, carta psicrométrica ni catálogos.

## 2. Matriz de archivos por agente

| Agente | Archivos que debes adjuntar |
|---|---|
| Claude principal | PDF SECOND_FLOOR_PLAN_REV02, DWG ACR, DXF ACR, Excel maestro; después, informes de Auxiliares 1–3, Copilot y Gemini. |
| Claude auxiliar 1 — Geometry/CAD | PDF SECOND_FLOOR_PLAN_REV02, `ACC José Peñalba.dwg`, `ACR_Jose_Penalba_REV00.dxf`. `Aire Aldo.dwg` solo opcional para comparación gráfica, nunca para datos. |
| Claude auxiliar 2 — Excel | Excel maestro, `MANUAL DE USO DEL EXCEL MAESTRO.docx`, `cooling-load-automation-starter architecture.docx`, y los PDF originales del capítulo 6 de Pita pertinentes. `CARGA DE ENFRIAMIENTO JOSÉ PEÑALBA.xlsx` y archivos de Alejandro Pinto solo como ejemplos de referencia, no fuente de datos del edificio. |
| Claude auxiliar 3 — Catalogues | PDF SECOND_FLOOR_PLAN_REV02, catálogos de manejadoras, catálogos de rejillas/difusores indicados en la sección 5. Cuando esté calculada la carga, adjuntar el schedule de cargas y CFM por recinto. |
| GitHub Copilot (VS Code) | No requiere subir archivos desde el chat si el repositorio local está sincronizado en `main`. Debe leer el Excel maestro y manual desde el workspace local. |
| Gemini | PDF SECOND_FLOOR_PLAN_REV02, `RAV-Panama-2013.pdf`, los 9 PDF de `COURSE_MATERIAL`, notas de clase pertinentes y carta psicrométrica imperial. |
| Grok | PDF SECOND_FLOOR_PLAN_REV02, Excel maestro y, cuando existan, memorias de carga, tabla de estados psicrométricos, duct schedule, diffuser schedule y ficha técnica de la UMA. |
| Autodesk AutoCAD Assistant | **No se adjunta ningún archivo.** No recibe archivos ni se conecta al repositorio. Trabaja solamente con el dibujo que el estudiante tenga abierto en AutoCAD; los resultados se copian y exportan manualmente como texto/CSV. |

### Rutas exactas de catálogos

**Manejadoras / UMA**
- `04_STANDARDS_AND_REGULATIONS/CATALOGS/CATALOGO-Unidad-manejadora-de-aire-CLCA-SVX01-EM-10062023.pdf`
- `04_STANDARDS_AND_REGULATIONS/CATALOGS/Catalogo-MANEJADORAS DE AIRE GENERAL.pdf`
- `04_STANDARDS_AND_REGULATIONS/CATALOGS/UMA CARRIER.pdf`

**Difusores y rejillas**
- `04_STANDARDS_AND_REGULATIONS/CATALOGS/Catalgo_rejillas.pdf`
- `04_STANDARDS_AND_REGULATIONS/CATALOGS/Catalogo-comercial-rejillas-difusores-HVAC-2025.pdf`

**Otros equipos**
- `Catálogo_Produto-CGAM(CG-PRC018C-ES) small.pdf`
- `york-chiller-brosur-ve-katalogu.pdf`
- `Model YMC2 Mod B Magnetic Bearing Centrifugal Liquid Chillers Engineering Guide (Form 160.84-EG1).pdf`
- `ANSI AHRI Standard 550 590-2023 (I-P).pdf`

Los agentes deben clasificar los tres últimos como material de chiller/agua helada o referencia de desempeño, según corresponda; no presentarlos como catálogos de UMA.

### Material académico

Los 9 módulos de clase son:
- `AC-VENT-REFR-01-2020.pdf`
- `AA-VENT-REFR-02-2020.pdf`
- `AA-VENT-REFR-03-2020.pdf`
- `AA-VENT-REFR-04-2020.pdf`
- `AA-VENT-REF-05-2020.pdf`
- `AA-VENT-REF-06-2020.pdf`
- `AA-VENT-REF-07-2020.pdf`
- `AA-VENT-REF-08-2020.pdf`
- `AA-VENT-REF-09-2020.pdf`

Ubicación: `04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/`

---

# 3. Claude principal — Coordinador de diseño HVAC

**Función:** decidir el alcance de una única zona térmica, integrar las auditorías de los auxiliares y consolidar la base de diseño. No debe repetir las auditorías profundas asignadas a los auxiliares, para conservar tokens.

**Adjuntar al iniciar:** PDF SECOND_FLOOR_PLAN_REV02, DWG ACR, DXF ACR y Excel maestro. Después añadir los entregables de Auxiliares 1–3, Copilot y Gemini.

### Prompt

Actúa como ingeniero HVAC principal y coordinador técnico del proyecto académico ACR José Peñalba 2026. El alcance de esta tarea es diseñar una sola zona térmica de la planta SECOND FLOOR y producir una memoria coherente con un plano CAD a escala.

Realiza una revisión de alcance, no repitas la auditoría detallada de fórmulas ni el inventario CAD que están asignados a tus auxiliares. Usa sus informes como evidencia cuando estén disponibles.

1. Evalúa las alternativas para delimitar una sola zona térmica continua de Second Floor. No asumas el uso de espacios que no estén rotulados o documentados.
2. Identifica qué recintos podrían compartir condiciones de control y cuáles deben excluirse o separarse por su uso.
3. Emite una decisión provisional de zona, con criterios, límites, inclusiones/exclusiones y datos que faltan.
4. Integra las dimensiones verificadas del auxiliar CAD; no uses medidas extraídas de píxeles.
5. Integra las condiciones exteriores/interiores verificadas por Gemini y los estados de las tablas del Excel auditadas por Auxiliar 2.
6. Comprueba que la carga sensible/latente, los CFM, psicrometría, ductos, terminales y UMA procedan de una misma base de datos.
7. Crea una lista priorizada de datos bloqueantes. No rellenes vacíos con supuestos ocultos.
8. Prepara el índice de la memoria final, pero no redactes resultados numéricos inexistentes.

**No modificar:** DWG original, DXF original ni Excel maestro. No inventar carga, CFM, dimensiones ni modelo de equipo.

**Entregables:**
- `ZONE_SCOPE_AND_DESIGN_INPUT_REGISTER_SECOND_FLOOR_REV00.md`
- `ENGINEERING_DECISIONS_LOG_SECOND_FLOOR_REV00.csv`

**Destino local:** `05_AUDITS/CLAUDE/`

---

# 4. Claude auxiliar 1 — Auditoría geométrica y arquitectónica CAD

**Función:** convertir la geometría arquitectónica de Second Floor en un inventario rastreable por recinto.

**Adjuntar:** PDF Second Floor + DWG ACR + DXF ACR. El DWG de Aldo es opcional y solo para comparar capas/simbología.

### Prompt

Actúa como auditor CAD especializado en coordinación HVAC. Inspecciona la planta SECOND FLOOR del proyecto ACR José Peñalba 2026 usando el DWG y DXF del estudiante. El PDF es la referencia visual. No uses medidas del plano de Aldo.

No modificar ningún archivo original. No dibujar ductos, difusores ni UMA en esta fase.

1. Confirma nombre, formato y versión de cada archivo.
2. Inspecciona unidades: `INSUNITS`, `MEASUREMENT`, `LUNITS`, `DIMLUNIT`, escala real de geometría y estilo de cotas. No infieras unidad por una variable aislada.
3. Identifica dimensiones arquitectónicas conocidas y contrástalas con geometría real mediante coordenadas/entidades.
4. Extrae cada recinto candidato: ID, rótulo visible, handle/entidad que lo delimita, vértices o límites, largo, ancho, área, perímetro, altura si existe, orientación, fachadas exteriores, ventanas/puertas y adyacencias.
5. Separa áreas interiores de circulaciones, baños, escaleras, exteriores, estacionamientos y patios.
6. Identifica espacios de uso desconocido como `UNKNOWN`; no les asignes ocupación.
7. Identifica zonas candidatas a ubicar una UMA/cuarto de máquinas y las posibles rutas de ductos, pero no las declares viables hasta coordinar alturas, vigas, cielo raso y mantenimiento.
8. Lista capas, bloques, XREF, layouts y entidades relevantes.
9. Compara el inventario con el PDF REV02. Reporta discrepancias.
10. Separa `MEASURED`, `READ_FROM_SOURCE`, `INFERRED` y `NOT_VERIFIABLE`.

No calcules cargas ni CFM. No inventes alturas ni dimensiones que no estén demostradas.

**Entregables:**
- `ROOM_GEOMETRY_SECOND_FLOOR_REV00.csv`
- `AUDIT_GEOMETRY_SECOND_FLOOR_REV00.md`
- `LAYER_BLOCK_INVENTORY_SECOND_FLOOR_REV00.csv`

**Destino local:** `05_AUDITS/CLAUDE/`

---

# 5. Claude auxiliar 2 — Auditoría del Excel de carga

**Función:** comprobar la lógica, fórmulas, referencias de tabla y cobertura real del libro maestro.

**Adjuntar:** Excel maestro + manual de uso + documento de arquitectura + capítulo/fuente de Pita correspondiente. Opcionalmente los Excel históricos como comparaciones.

### Prompt

Actúa como auditor independiente de modelos de cálculo HVAC en Excel. Examina el archivo `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` y sus documentos de uso/origen. No modifiques ni sobrescribas el libro maestro.

1. Enumera hojas, rangos de entrada, fórmulas, nombres definidos, validaciones, tablas, vínculos externos y celdas bloqueadas.
2. Distingue datos fuente, datos de ejemplo, entradas del usuario, resultados calculados y estados de validación.
3. Confirma que los datos Washington D.C., 40°N, julio, 14 h, 78°F interior, 91°F DB exterior y la fila de cubierta 1,200 ft² son valores demostrativos y no datos de ACR Panamá.
4. Audita la trazabilidad entre Tablas 6.1, 6.2, 6.3, 6.4 y el índice canónico.
5. Verifica los lookups por selección, hora, orientación, grupo constructivo, mes y latitud.
6. Revisa la ecuación de corrección CLTD/DTCEe. Explica las constantes de referencia 78°F y 85°F según la fuente; no las elimines sin justificación.
7. Detecta errores de signos, rangos desplazados, fórmulas faltantes, resultados hardcoded, dobles conteos y filas con estado READY que no tengan evidencia.
8. Revisa la diferencia entre pruebas de ejemplo PASS y verificación completa del dataset.
9. Enumera los componentes que aún no cubre integralmente: carga solar por vidrio, personas, equipo, ventilación, infiltración y otras filas que correspondan a la fuente.
10. Propón cómo crear una copia `SECOND_FLOOR_WORKING` sin valores del ejemplo, manteniendo intacto el maestro.

Para cada observación incluye hoja/celda, fórmula actual, resultado, fórmula esperada o criterio fuente, impacto y prueba de corrección. No calcules la carga del edificio sin inventario real de entradas.

**Entregables:**
- `AUDIT_EXCEL_MASTER_REV00.md`
- `EXCEL_FORMULA_MAP_REV00.csv`
- `PROJECT_WORKBOOK_IMPLEMENTATION_PLAN_REV00.md`

**Destino local:** `05_AUDITS/CLAUDE/`

---

# 6. Claude auxiliar 3 — Selección de catálogos UMA y difusores

**Función:** leer los catálogos de clase y preparar una matriz técnica de modelos utilizables, sin seleccionar equipo prematuramente.

**Adjuntar:** PDF SECOND_FLOOR_PLAN_REV02 y todos los catálogos de manejadoras/rejillas/difusores de la sección 2, incluidos los incorporados recientemente: CATALOGO DE UMA JOHNSON.pdf y CM_YSM_Air_Handling_Unit_Catalogue_(1).pdf. Comparar también Carrier y manejadoras generales. Cuando esté calculada la carga, adjuntar el schedule de cargas y CFM por recinto.

### Prompt

Actúa como ingeniero de selección de equipos HVAC. Examina todos los catálogos de clase adjuntos y crea una matriz de productos candidatos para una sola zona de Second Floor. No asumas que YORK es obligatorio; es una preferencia del profesor que debe considerarse junto con la disponibilidad de datos y la aptitud técnica.

1. Clasifica cada catálogo por tipo de producto: UMA/AHU, chiller, difusor, rejilla u otro accesorio.
2. Identifica fabricante, serie/modelo, configuración, capacidades publicadas, rango de CFM, ESP, serpentín, tensión, dimensiones y requisitos de mantenimiento, citando página.
3. En catálogos de difusores, extrae tipo, tamaño, neck, face, CFM recomendado, throw, NC, presión y tabla de selección.
4. Distingue datos publicados de valores que no aparecen.
5. No uses YORK YMC2 ni un catálogo de chiller como si fuera una manejadora.
6. Prepara una comparación de los modelos de UMA disponibles, pero no declares seleccionado ninguno mientras no exista carga total/sensible, CFM, aire exterior, ESP y condiciones psicrométricas.
7. Identifica qué modelo sería apto para DX o agua helada y qué requisitos adicionales necesitaría cada sistema.
8. No extrapoles curvas ni capacidades. Si el catálogo no incluye el dato, escribe `NOT PUBLISHED`.
9. Indica qué modelo de difusor puede atender los CFM terminales cuando estén disponibles; no selecciones por área de recinto.

**Entregables:**
- `CATALOG_CLASSIFICATION_AND_AHU_MATRIX_REV00.md`
- `DIFFUSER_CATALOG_MATRIX_REV00.csv`
- `CATALOG_DATA_GAPS_REV00.csv`

**Destino local:** `05_AUDITS/CLAUDE/`

---

# 7. GitHub Copilot — Automatización y QA del workbook en VS Code

**Función:** automatizar controles reproducibles en el workspace local. No duplicar el trabajo de criterio fuente del Claude Auxiliar 2.

**Acceso:** Copilot es el único agente de esta lista, aparte de ChatGPT, que tiene acceso al workspace de VS Code. Debe trabajar en `main`.

### Prompt

Actúa como ingeniero de automatización y QA de hojas de cálculo para el proyecto ACR José Peñalba 2026. El repositorio local debe estar sincronizado con la rama `main`.

Lee el Excel maestro y el manual. No modifiques el archivo maestro ni sus fórmulas.

Implementa una herramienta reproducible que:
1. Verifique existencia, tamaño, hojas, rangos usados, fórmulas y nombres definidos del libro.
2. Detecte valores de ejemplo que no corresponden a Panamá (Washington DC, 40°N, July, 14 h, 1,200 ft², etc.).
3. Detecte celdas de entrada vacías que sean obligatorias para activar un cálculo.
4. Localice fórmulas faltantes en las filas del registro maestro.
5. Detecte textos de error, referencias rotas y vínculos a otros libros.
6. Compruebe si el Dashboard y Table Index muestran estados coherentes con las hojas de datos.
7. Genere un reporte de QA legible y un CSV con fórmulas/rangos afectados.
8. Prepare tests unitarios para los controles clave.
9. Prepare el proceso de creación de una copia de trabajo, pero no la genere ni modifique hasta tener autorización y datos reales.
10. No cree una carga del edificio ni rellene inputs con estimaciones ocultas.

**Archivos nuevos permitidos:**
- `06_AUTOMATION/EXCEL/audit_acr_cooling_load_master.py`
- `06_AUTOMATION/PYTHON/tests/test_acr_cooling_load_master.py`
- `05_AUDITS/COPILOT/QA_EXCEL_MASTER_REV00.md`
- `05_AUDITS/COPILOT/EXCEL_FORMULA_COVERAGE_REV00.csv`

Trabaja solo en `main`; no crear ramas. No borrar archivos, no reescribir el historial y no sobrescribir el XLSX maestro. Antes de terminar, informa qué archivos nuevos creaste y qué pruebas ejecutaste.

---

# 8. Gemini — Condiciones climáticas y verificación reglamentaria de Panamá

**Función:** localizar condiciones exteriores y requisitos de ventilación aplicables al hotel del proyecto en Los Santos Province, Azuero, sin inventar la localidad exacta.

**Datos del sitio confirmados por el estudiante (2026-12-06):**
- Tipo de edificio: **hotel**.
- Ubicación conocida: **provincia de Los Santos, región de Azuero, Panamá**.
- Municipio, corregimiento, dirección exacta, coordenadas y altitud: **PENDIENTES**. No inferir Las Tablas, Chitré, Pedasí, Tonosí u otra localidad por contexto.
- La lámina SECOND FLOOR muestra camas, aparatos sanitarios, una circulación central, escaleras y símbolos X. No tiene rótulos de recintos; separar uso hotelero confirmado a nivel de edificio de la clasificación tentativa de cada celda.

**Adjuntar:** PDF SECOND_FLOOR_PLAN_REV02, RAV-Panama-2013.pdf, los 9 módulos del curso, notas pertinentes y carta psicrométrica imperial.

### Prompt actualizado para Gemini

Actúa como investigador técnico HVAC especializado en Panamá. Actualiza la base de diseño climático y reglamentaria para la zona seleccionada de SECOND FLOOR de un hotel en la provincia de Los Santos, Azuero.

1. Usa como dato confirmado por el estudiante que el proyecto es un **hotel en la provincia de Los Santos, Azuero**. No digas que toda ubicación es desconocida. Mantén municipio, corregimiento, dirección, coordenadas y altitud como pendientes hasta obtenerlos.
2. Identifica y compara las estaciones meteorológicas ETESA de Los Santos y las estaciones vecinas potencialmente representativas. Indica nombre, ubicación, elevación, distancia aproximada solo cuando se conozcan coordenadas, disponibilidad temporal y variables medidas. Puedes preparar una lista corta de estaciones candidatas, pero **no declares una estación definitiva ni condiciones de diseño finales sin municipio/corregimiento y altitud del hotel**.
3. Examina el RAV-Panama-2013.pdf y extrae resolución, publicación, secciones, tablas, valores y unidades relevantes con páginas concretas.
4. Verifica el estado reglamentario actual y posibles modificaciones/interpretaciones posteriores con fuentes oficiales de JTIA, Gaceta Oficial, Procuraduría y ETESA. Cita enlace, número, fecha, página/tabla y fecha de consulta. Distingue cambios en el comité consultivo de cambios al texto técnico del RAV.
5. Identifica condiciones exteriores de diseño pertinentes a Los Santos, distinguiendo máximos climatológicos absolutos de condiciones coincidentes DB/WB o DB/RH. No combines máximos no coincidentes.
6. Evalúa abril a las 15:00 como hipótesis temporal del estudiante. Busca series horarias de ETESA para las estaciones candidatas de Los Santos; compara abril con otros meses y horas cuando los datos disponibles lo permitan. No supongas que abril/15:00 es el máximo válido solo porque el estudiante lo indicó.
7. Usa el **uso hotelero confirmado** para identificar las categorías normativas potenciales (por ejemplo, guest rooms, hotel corridors, public toilets, stairways u otras que realmente correspondan). La distribución gráfica no tiene rótulos, así que marca cada espacio como candidato y solicita confirmación de su función antes de fijar ocupación y ventilación definitiva. Extrae los mínimos de ventilación exterior por personas y área de la tabla normativa aplicable.
8. Verifica condiciones interiores, requisitos de cuarto de máquinas, espacios de ductos, tomas/descargas y aire exterior, con las páginas concretas del RAV.
9. Explica cómo trasladar DB/WB/RH a la carta psicrométrica imperial y qué datos requieren altitud/presión barométrica. No plotees estados de diseño usando una presión asumida sin indicarla.
10. Separa norma obligatoria, material académico, recomendación de fabricante, dato confirmado por el estudiante e inferencia de ingeniería.
11. Cierra con una lista priorizada de los datos que aún debe confirmar el estudiante; no bloquees el trabajo preliminar que sí pueda realizarse con la provincia y uso ya conocidos.

**Entregable actualizado:** CLIMATE_AND_REGULATORY_DESIGN_BASIS_SECOND_FLOOR_REV01.md

**Destino local:** 05_AUDITS/GEMINI/

---
# 9. Grok — Revisión técnica independiente y recálculo

**Función:** buscar errores de principio y recalcular resultados que produzcan los otros agentes. No confiar en resultados solo por provenir de una IA.

**Adjuntar inicialmente:** PDF Second Floor y Excel maestro. Cuando existan, adjuntar memoria de carga, room schedule, psychrometric state table, duct schedule, diffuser schedule y fichas de equipos.

### Prompt

Actúa como revisor independiente HVAC. Tu trabajo es cuestionar y recalcular, no validar por cortesía los resultados de los otros agentes.

En la fase inicial:
1. Construye una lista de comprobaciones para el cálculo de carga por conducción, vidrio/solar, personas, iluminación, equipos, ventilación e infiltración.
2. Identifica datos indispensables y unidades.
3. Revisa la metodología de cálculo de aire sensible, psicrometría, mezcla aire exterior/retorno, igual fricción, pérdidas de accesorios y selección de difusores.
4. Explica las condiciones en que aplica `CFM = Qs/(1.08 × ΔT)` y los errores de usar carga total en esa ecuación.
5. Explica por qué `CFM_i = CFM_total × A_i/A_total` no reemplaza el cálculo por recinto.
6. Prepara un esquema de verificación independiente para los resultados que lleguen de Claude, Copilot y Gemini.
7. No inventes valores de proyecto ni selecciones un equipo antes de conocer la carga/CFM/ESP.

Cuando recibas resultados numéricos, recalcula desde los datos primarios. Para cada discrepancia reporta entrada, fórmula, sustitución, resultado independiente, tolerancia, fuente y consecuencia. Revisa unidades IP, redondeos, sensible/latente/total y consistencia entre Excel/CAD/catálogo.

**Entregable inicial:**
- `INDEPENDENT_HVAC_METHOD_REVIEW_REV00.md`

**Entregable posterior:**
- `INDEPENDENT_HVAC_CALCULATION_QA_REV01.md`

**Destino local:** `05_AUDITS/GROK/`

---

# 10. Autodesk AutoCAD Assistant — Auditoría manual dentro de AutoCAD

**Limitación operativa:** no admite subir DWG/PDF/XLSX, no está conectado a GitHub, no tiene acceso al repositorio ni puede sincronizar con VS Code. Solo puede consultar el dibujo actualmente abierto, producir instrucciones y generar texto/CSV que el estudiante copiará o exportará manualmente.

**Preparación del estudiante:** abrir una copia de trabajo del DWG ACR. No ejecutar estas pruebas sobre el original protegido.

### Prompt para pegar en AutoCAD Assistant

Estoy desarrollando un proyecto académico HVAC. El dibujo abierto es una copia de trabajo del DWG ACR José Peñalba. Trabaja exclusivamente en modo de consulta y auditoría.

No muevas, borres, crees ni edites entidades. No cambies variables de sistema. No crees ductos ni bloques. No asumas que el dibujo está en pies o pulgadas por el valor de INSUNITS.

Necesito que me guíes para obtener y documentar:

1. Nombre del dibujo activo y ruta.
2. Variables `INSUNITS`, `MEASUREMENT`, `LUNITS`, `DIMLUNIT`, `UNITS` y configuración de cotas.
3. Capas existentes: nombre, color, tipo de línea, grosor, encendida/apagada, congelada/bloqueada.
4. XREFs, imágenes, PDF underlays, layouts y escalas de viewport.
5. Inventario de bloques/entidades visibles en Second Floor.
6. Dimensiones verificables de muros, vanos y recintos con `DIST`, `LIST` y `PROPERTIES`.
7. Áreas y perímetros solo de polilíneas cerradas que representen límites reales de recintos.
8. Identificadores/handles, capas y coordenadas de los elementos relevantes.
9. Una exportación CSV del inventario de bloques/entidades por capa mediante `DATAEXTRACTION`, si el dibujo lo permite.
10. Un procedimiento para comparar el resultado con el PDF SECOND_FLOOR_PLAN_REV02.pdf REV02.

Primero explica los comandos y luego espera a que el usuario ejecute cada uno y te entregue los resultados. No declares una unidad real si no se ha contrastado con una dimensión arquitectónica conocida. Si no existen límites cerrados de habitaciones, indícalo; no los crees durante esta auditoría.

Al terminar, entrega:
- resumen en texto plano;
- tabla CSV de capas;
- tabla CSV de entidades/bloques;
- lista de dimensiones/áreas con su evidencia;
- observaciones y datos no verificables.

No afirmes que has guardado archivos en el repositorio. El usuario exportará/copiará manualmente los resultados.

**Guardar manualmente por el estudiante en:**
- `05_AUDITS/AUTOCAD_ASSISTANT/AUTOCAD_VARIABLES_AND_UNITS_REV00.md`
- `05_AUDITS/AUTOCAD_ASSISTANT/SECOND_FLOOR_LAYER_INVENTORY_REV00.csv`
- `05_AUDITS/AUTOCAD_ASSISTANT/SECOND_FLOOR_ENTITY_INVENTORY_REV00.csv`

---

## 11. Secuencia de ejecución recomendada

Para evitar tareas duplicadas y bloquear menos trabajo:

**Grupo A — iniciar en paralelo**
1. Claude auxiliar 1: geometría y habitaciones.
2. Claude auxiliar 2: auditoría del Excel.
3. Claude auxiliar 3: catálogos UMA/difusores.
4. Gemini: clima, ventilación y RAV.
5. Copilot: scripts de QA del Excel y cobertura de fórmulas.
6. Autodesk Assistant: variables, capas, XREF y extracción manual del DWG.

**Grupo B — revisión independiente**
7. Grok: metodología inicial ahora; recálculo independiente cuando existan los resultados.

**Grupo C — integración**
8. Claude principal: una vez recibidos los artefactos del Grupo A, definir la zona final y consolidar la base de diseño.

No pedir a todas las IAs que calculen la carga al mismo tiempo: primero se necesita un inventario geométrico único y una base de condiciones común.

## 12. Entregables que deben regresar a ChatGPT para auditoría

1. Inventario geométrico CSV y reporte CAD.
2. Auditoría del libro maestro y mapa de fórmulas.
3. Matriz de catálogos de UMA y difusores.
4. Condiciones exteriores/interiores y base RAV/ETESA.
5. Reporte de QA automatizado de Copilot.
6. CSV/texto extraído manualmente de AutoCAD Assistant.
7. Decisión de una sola zona térmica.

ChatGPT contrastará cálculos, unidades, normativa, resultados de fabricantes y discrepancias. Los estados de observaciones serán: `ABIERTO`, `EN PROCESO`, `CORREGIDO`, `VERIFICADO` y `NO VERIFICABLE`.

## 13. Control de versión y ubicación

Todos los nuevos archivos se colocan en el repositorio local sincronizado con `main`. No crear ramas. No sobrescribir originales. Mantener los reportes de cada IA en su carpeta asignada. Una vez recibidos, ChatGPT prepara la auditoría consolidada y autoriza la siguiente fase de cálculo.

La entrega final exigida por el profesor debe ser **un solo PDF** que contenga:
- cálculo de carga de enfriamiento de una zona;
- análisis psicrométrico con puntos y procesos trazables;
- trazado de ductos y difusores a escala;
- selección y justificación de la manejadora de aire.

Los XLSX, CSV, DWG/DXF y auditorías son respaldos del proceso, no sustitutos del PDF único de Teams.
