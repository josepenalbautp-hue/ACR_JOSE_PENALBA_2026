> **AVISO: DOCUMENTO HISTÓRICO SUPERSEDED.** Este paquete estaba basado en GROUND FLOOR, pero el estudiante corrigió el alcance. No ejecutar estos prompts. Utilizar exclusivamente `05_AUDITS/WORK_ORDERS/PROMPTS_MULTIAGENT_ACR_SECOND_FLOOR_REV02.md`, que define SECOND FLOOR como planta correcta y está vigente en `main`.

# ORDENES DE TRABAJO PARA REVISION EN PARALELO — ACR GROUND FLOOR

**Fecha:** 2026-12-06  
**Entrega:** un solo PDF en Teams, vencimiento 2026-12-06 23:59 (Panamá)  
**Planta elegida:** GROUND FLOOR, por ser la selección final comunicada por el estudiante.  
**Regla común:** usar exclusivamente la rama `main`; no crear ramas adicionales. No editar ni sobrescribir el DWG original, el DXF de referencia ni el libro maestro. Cada agente trabaja en su copia o en modo consulta. No inventar dimensiones, datos meteorológicos, cargas, caudales, catálogo, ediciones normativas ni requisitos del profesor.

## Claude — Inventario arquitectónico y auditoría geométrica

Adjuntar: `GROUND_FLOOR_PLAN_REV02.pdf`, `ACC José Peñalba.dwg` y `ACR_Jose_Penalba_REV00.dxf` (si puede leerlo).

**Prompt:**

Actúa como auditor CAD HVAC. Examina exclusivamente la planta GROUND FLOOR del proyecto ACR José Peñalba 2026. El plano de Aldo, si se adjunta, es solo referencia gráfica y no fuente de dimensiones ni criterios de diseño. No modifiques ningún DWG/DXF. Levanta un inventario trazable por recinto: etiqueta/nombre visible, handle o identificador si está disponible, límites geométricos, dimensiones, área, altura solo si está documentada, puertas, ventanas y exposición/orientación si pueden establecerse. Determina las unidades reales a partir de cotas/dimensiones contrastables; no infieras unidades desde INSUNITS aislado. Señala los recintos candidatos a acondicionar, posibles ubicaciones de UMA/cuarto mecánico y conflictos espaciales. Separa MEDIDO, LEÍDO, INFERIDO y NO VERIFICABLE. No calcules cargas ni CFM todavía. Devuelve `INVENTORY_GROUND_FLOOR_REV00.csv` y `AUDIT_GEOMETRY_GROUND_FLOOR_REV00.md` en `05_AUDITS/CLAUDE/`, con evidencia, ubicación exacta, método de verificación y pendientes. No copies automáticamente el método de área como reparto final del aire. Si no puedes medir una dimensión, déjala en blanco.

## GitHub Copilot — Auditoría del Excel maestro

Trabaja desde la copia local del repositorio y revisa `04_STANDARDS_AND_REGULATIONS/EXCEL/Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx`, su manual DOCX y los documentos de arquitectura asociados.

**Prompt:**

Actúa como QA independiente de un modelo de cálculo de carga de enfriamiento HVAC. Audita el libro existente SIN modificarlo. Identifica hojas, rangos de entrada, unidades, fórmulas, dependencias, fórmulas externas, celdas sin fórmula, fórmulas copiadas incorrectamente, referencias rotas, valores hardcoded y tratamiento de cargas sensibles/latentes. Contrasta estructura y método con el manual de uso y el material de clase disponible. No inventes entradas ni ejecutes una carga de diseño sin geometría/condiciones reales. Propón un plan de copia de trabajo para GROUND FLOOR, preservando el archivo maestro. Ejecuta una comprobación reproducible de errores de fórmulas si es viable. Entrega `QA_EXCEL_MASTER_REV00.md` y `EXCEL_FORMULA_MAP_REV00.csv` en `05_AUDITS/COPILOT/`. No guardes cambios en el libro original ni cambies fórmulas todavía.

## Gemini — Base de diseño, clima y referencias reglamentarias

Adjuntar la planta PDF, RAV-Panama-2013.pdf y los módulos de clase pertinentes.

**Prompt:**

Actúa como investigador HVAC para un proyecto académico en Panamá. Primero extrae del plano/documentación el municipio y sitio exacto del edificio. No uses automáticamente la ubicación de la universidad como ubicación del edificio. Investiga condiciones exteriores de diseño relevantes para enfriamiento (temperatura de bulbo seco, humedad coincidente/temperatura coincidente de bulbo húmedo, altitud/presión si aplica), distinguiendo datos climatológicos históricos de condiciones de diseño ASHRAE. Prioriza fuentes oficiales, ASHRAE y normas aplicables; incluye URL, edición, fecha y página/tabla. Verifica la vigencia y aplicabilidad del RAV-Panama-2013 sin asumir que es la única norma pertinente. No extrapoles una estación meteorológica distante sin justificarla. Devuelve una tabla de condiciones propuestas, trazabilidad de fuentes, incertidumbres y preguntas pendientes en `05_AUDITS/GEMINI/CLIMATE_AND_REGULATORY_BASIS_REV00.md`. No inventes datos ni calcules la carga mientras falte el sitio exacto.

## Grok — Revisión independiente de metodología y cálculos

Adjuntar cuando estén disponibles: libro de carga de trabajo, memoria de cálculos, tabla de caudales, carta psicrométrica marcada, tabla de ductos y selección de UMA.

**Prompt:**

Actúa como revisor HVAC escéptico. No vuelvas a diseñar el sistema desde cero ni aceptes resultados por autoridad de otra IA. Recalcula independientemente las ecuaciones y balances suministrados. Revisa: Btu/h sensible/latente/total, TR = Btu/h / 12,000, CFM = Qs/(1.08 × delta-T) bajo las hipótesis de aire estándar, ventilación e infiltración sin doble conteo, mezcla psicrométrica por masa de aire seco, consistencia de entalpía/humidity ratio, caudal acumulado en cada segmento, igual fricción, velocidades, pérdidas de accesorios, balance de terminales, selección de difusores y coincidencia entre capacidad/CFM/ESP de la UMA. Identifica errores de unidades IP, factores usados fuera de sus condiciones, redondeos, supuestos sin fuente y discrepancias entre plano, Excel y catálogo. Cada hallazgo debe incluir cálculo alternativo reproducible, prioridad, impacto y prueba de corrección. Entrega `INDEPENDENT_HVAC_QA_REV00.md` en `05_AUDITS/GROK/`. No modifiques el DWG/XLSX.

## Autodesk Assistant — Consulta del dibujo activo, sin cambios

**Prompt:**

Solo en modo consulta. Confirma nombre del archivo abierto, unidades reales del modelo, INSUNITS, MEASUREMENT, LUNITS, escala de geometría frente a una dimensión arquitectónica conocida, lista de capas HVAC existentes y su estado, XREFs, layouts y límites. Para GROUND FLOOR, identifica nombres de recintos y dimensiones que AutoCAD pueda leer. No crees, muevas, borres ni modifiques entidades/capas; no cambies variables del dibujo. Devuelve comandos y evidencia (DIST, LIST, PROPERTIES, LAYER, XREF) para reproducir los resultados. Separa lo que puede verificar de lo que no puede concluir.

## ChatGPT — Revisión técnica independiente

ChatGPT contrastará los artefactos entregados por los otros agentes, verificará la aritmética y consistencia entre carga, psicrometría, caudales, ductos, difusores, UMA y PDF, y mantendrá el registro de observaciones. Ningún resultado será marcado como VERIFICADO por el solo hecho de haber sido generado por una IA.

## Coordinación para evitar conflictos

- Solo el estudiante/operador CAD dibuja después de autorizar un trazado revisado.
- Claude audita geometría; no modifica el dibujo.
- Copilot audita el Excel; no modifica el maestro.
- Gemini investiga condiciones y normas; no asume ubicación.
- Grok recalcula resultados ya documentados; no modifica los archivos fuente.
- Autodesk Assistant consulta el dibujo activo y no hace cambios.
- Ningún agente trabaja simultáneamente en el mismo archivo editable.
- Cada archivo se guarda en la carpeta asignada y se importa luego a la rama de trabajo mediante commit separado.
