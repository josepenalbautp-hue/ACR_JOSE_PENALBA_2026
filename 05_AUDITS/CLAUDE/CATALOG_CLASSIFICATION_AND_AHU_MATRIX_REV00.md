# CATALOG CLASSIFICATION AND AHU CANDIDATE MATRIX — REV00

**Proyecto:** Second Floor — una sola zona (zona por identificar)  
**Revisión:** REV00 — auditoría documental preliminar  
**Fecha:** 06-Dec-2026  
**Base documental:** archivos incluidos en `air conditioning and refrigeration.rar`  
**Destino:** `05_AUDITS/CLAUDE/`

## 1. Dictamen ejecutivo

**No se selecciona una UMA, chiller, difusor ni rejilla en REV00.** El paquete recibido no contiene la carga total y sensible de la zona, el caudal de impulsión, el aire exterior de diseño, la presión estática externa calculada ni el estado psicrométrico de diseño. El plano `SECOND_FLOOR_PLAN_REV02.pdf` permite ver la distribución arquitectónica, pero no identifica los recintos por nombre ni proporciona cotas o escala verificable; por tanto, tampoco permite definir inequívocamente qué recinto constituye la zona solicitada ni obtener caudales terminales.

Los catálogos sí permiten conformar una **lista corta documental** de manejadoras:

- **Carrier 39M:** candidato técnicamente flexible para DX o agua helada. El catálogo remite la selección final de serpentín, ventilador y prestaciones a AHUBuilder; no existe una capacidad ni ESP universal de la familia.
- **YORK YAH:** familia con tablas extensas de capacidad de enfriamiento por agua helada y calentamiento por agua caliente, caudales y dimensiones por modelo. El documento no publica serpentín DX; el dato `Nominal external total pressure` no debe confundirse con ESP.
- **YORK YSM:** publica ESP máximo de 1,000 Pa y tablas de serpentín de agua helada/caliente por tamaño y número de filas. DX no aparece publicado.
- **FB (catálogo Bohn):** dispone de capacidades total/sensible, caudal, conexiones de agua, motores y dimensiones por modelo. La opción de refrigerante está marcada como actualmente no disponible en la nomenclatura; se mantiene como candidato de agua helada, sujeto a selección y confirmación.
- **YORK YMB/YPS:** la documentación publica opciones de cooler de agua/glicol/freón; faltan valores de capacidad y ESP por unidad, por lo que requieren selección del fabricante.
- **Trane Quantum CLCA:** es un manual IOM, no un catálogo de selección; confirma procedimientos de instalación para bobinas de refrigerante y agua, pero no proporciona prestaciones de un modelo concreto.

**Preferencia YORK:** se considera como criterio de evaluación, no como obligación. El paquete ofrece datos de selección más completos en YAH/YSM para sistemas hidrónicos, mientras que Carrier 39M es el más explícito en la ruta de selección tanto DX como agua helada. La decisión debe basarse en carga, aire, ESP, condiciones psicrométricas, arquitectura del sistema, disponibilidad local, servicio y costo de ciclo de vida.

## 2. Alcance e inventario de archivos

El RAR contiene **14 PDF y 1 XLSX** (15 archivos). Las notas previas mencionaban 11 PDF, pero el inventario real del archivo comprimido es el siguiente.

| Archivo | Clasificación | Fabricante / entidad | Uso en esta auditoría |
|---|---|---|---|
| `CATALOGO DE UMA JOHNSON.pdf` | UMA/AHU | YORK / Johnson Controls — YAH | Candidato de agua helada; datos nominales por tamaño |
| `CM_YSM_Air_Handling_Unit_Catalogue_(1).pdf` | UMA/AHU | YORK / Johnson Controls — YSM | Candidato hidrónico; publica ESP máximo y tablas de serpentín |
| `UMA CARRIER.pdf` | UMA/AHU | Carrier — 39M (39MN interior / 39MW exterior) | Candidato DX o agua helada; selección final vía AHUBuilder |
| `CATALOGO-Unidad-manejadora-de-aire-CLCA-SVX01-EM-10062023.pdf` | UMA/AHU — manual IOM | Trane — Quantum CLCA | Evidencia de instalación/mantenimiento, no de selección de capacidad |
| `Catalogo-MANEJADORAS DE AIRE GENERAL.pdf` | UMA/AHU | Familia FB; contacto/editorial Bohn México | Candidato hidrónico; refrigerante marcado no disponible |
| `york-chiller-brosur-ve-katalogu.pdf` | Catálogo mixto: AHU, fan-coil, chillers y otros | YORK | AHU YMA/YMA-C/YMB/YPS/YTA en pp.82–86; fan-coil en otras secciones; no clasificar todo el PDF como chiller |
| `Model YMC2 Mod B Magnetic Bearing Centrifugal Liquid Chillers Engineering Guide (Form 160.84-EG1).pdf` | Chiller | YORK — YMC2 | Excluir de la matriz de UMA |
| `Catálogo_Produto-CGAM(CG-PRC018C-ES) small.pdf` | Chiller | Trane — CGAM | Excluir de la matriz de UMA |
| `ANSI AHRI Standard 550 590-2023 (I-P).pdf` | Norma de rating de chillers/bombas de calor | AHRI / ANSI | Norma de referencia; no es equipo |
| `pdf-manual-ari-del-tecnico-en-refrigeracion_compress.pdf` | Manual de referencia de refrigeración | ARI / autor/editor no identificado en el escaneo | No es catálogo de producto; escaneado y sin texto digital legible |
| `Catalogo-comercial-rejillas-difusores-HVAC-2025.pdf` | Difusores, rejillas y accesorios | Laminaire | Fuente principal para la matriz de difusores |
| `Catalgo_rejillas.pdf` | Rejillas de retorno, puerta y toma/expulsión de aire | Koolair — Serie 20.2 | No contiene difusores de suministro identificados |
| `SECOND_FLOOR_PLAN_REV02.pdf` | Plano arquitectónico | Proyecto | No define una zona/caudal terminal ni contiene cotas/escala verificable |
| `GROUND_FLOOR_PLAN_REV02.pdf` | Plano arquitectónico | Proyecto | Contexto; no es fuente de carga de Second Floor |
| `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` | Libro/plantilla de cálculo de carga | Autoría no verificada | Ejemplo de local en Washington, D.C.; no representa el Second Floor |

### Clasificación de productos Laminaire y Koolair

- **Laminaire:** difusores de techo L-JS, L-AV, L-CL; difusores redondos L-DR1000 y L-SP; difusor lineal L-SD; difusores de cono L-1100-A/L-1200-A/L-1300-A/L-TD; perforados L-ED1/L-A2/L-FL/L-PC; rotacionales L-RD. El catálogo también incluye rejillas de suministro (aprox. pp.34–58), rejillas de retorno (aprox. pp.60–94) y accesorios (pp.207–221).
- **Koolair Serie 20.2:** rejillas de retorno 20-45/21-45, rejillas de retícula, rejillas de puerta y rejillas de toma de aire exterior/expulsión. Sus tablas de selección publican caudal, presión estática y nivel sonoro (catálogo PDF pp.4, 7, 10 y 13; ejemplo de selección p.5). **No se debe tratar una rejilla de retorno como difusor de suministro.**

## 3. Criterios de lectura y control de datos

1. `NOT PUBLISHED` significa que el dato no aparece en el documento fuente consultado. No se sustituye con estimaciones.
2. `PUBLISHED — TABLE / NOT TRANSCRIBED` significa que existe una tabla rasterizada o comprimida, pero no se transcribe un valor que no se pueda verificar visualmente de forma fiable.
3. Las capacidades de serpentín se conservan junto con las condiciones de entrada/salida publicadas. No son una capacidad universal ni una selección de la zona.
4. CFM convertido de m³/h o m³/s se identifica como **conversión de unidades**, no como un rating CFM publicado por el fabricante.
5. Presión publicada como `external total pressure` no se etiqueta como ESP. Presión de ventilador, presión total, presión estática de serpentín y ESP de sistema no son valores intercambiables.
6. Las tablas de difusor se usan para seleccionar un terminal solamente cuando se conoce el CFM real que debe entregar ese terminal. No se selecciona por área del recinto.

## 4. Matriz comparativa de UMA/AHU

### 4.1 Comparación a nivel de familia

| Fabricante / familia | Configuración publicada | Capacidad / caudal publicado | ESP / presión publicada | Serpentín / sistema | Tensión | Dimensiones | Mantenimiento publicado | Estado documental para una zona |
|---|---|---|---|---|---|---|---|---|
| YORK YAH | UMA central de techo; ventilador centrífugo de doble entrada, curva hacia adelante, transmisión por banda; filtro externo | 10 tamaños; 1,500–15,000 m³/h (≈883–8,828 CFM convertidos). Enfriamiento nominal 8.2–252.2 kW según tamaño/filas/retorno o aire fresco | Tabla publica `Nominal external total pressure` 170–335 Pa por filas/modelo. **No es ESP**: el catálogo lo define como presión total externa de descarga, excluyendo la caída interna de la unidad | Serpentín de agua helada con tubos de cobre/aletas; tablas p.8–9. Serpentín de agua caliente p.10. DX: `NOT PUBLISHED` | 380V/3N/50Hz; 380–415V/3N/50Hz; 460V/3N/60Hz; 380V/3N/60Hz; 230V/3N/60Hz; 4 hilos | Por modelo, L×W×H; 860–1,170 × 850–2,625 × 417–736 mm (tabla detallada abajo) | Filtro nylon extraíble por lateral o fondo; motor IP55, clase F, rodamientos autolubricados. Intervalos: `NOT PUBLISHED` | Candidato hidrónico con buen nivel de datos; no dimensionable sin carga/CFM/ESP/psicrometría |
| YORK YSM | UMA central de doble pared, modular 95 mm; panel 25/50 mm; módulos de mezcla, filtración, serpentín, ventilador, humidificación y recuperación | 40 tamaños estándar; 1,200–99,180 m³/h (≈706–58,386 CFM convertidos) | Máximo ESP publicado: 1,000 Pa (familia) | Agua helada 7/12°C; serpentín Cu/Al, 4/6/8 filas en tabla de enfriamiento; agua caliente 60/50°C en tabla de calefacción. DX: `NOT PUBLISHED` | `NOT PUBLISHED` | Se define por módulos de 95 mm y secciones; sección y longitud dependen de configuración. No existe dimensión total de una unidad específica | Filtros con marcos extraíbles; paneles/puertas desmontables; bandeja de drenaje seco; intervalos: `NOT PUBLISHED` | Candidato hidrónico con ESP máximo de familia publicado; requiere selección de tamaño, serpentín y secciones |
| Carrier 39M | 39MN interior / 39MW exterior; tamaños 03–110; doble pared R-13; ventilador airfoil/curvado/plenum/arrays, VFD y controles opcionales | 1,500–60,500 CFM nominales para familia | ESP de unidad: `NOT PUBLISHED` como rating fijo. Se selecciona ventilador con caudal y ESP calculado del sistema | Opciones de bobina de agua helada y DX. DX con circuitos entrelazados, TXV y carga mínima por circuito que debe verificarse. También hay agua caliente/vapor/eléctrica/gas | Alimentación de motor/unidad: `NOT PUBLISHED` como valor genérico. Ejemplo de 460V/3ph/60Hz en p.19 es un ejemplo de selección de calefacción eléctrica, no la especificación del AHU elegido | Dimensiones por tamaño y configuración, tablas/dibujos desde p.20; unidad exacta: `NOT PUBLISHED` hasta seleccionar tamaño/secciones | Paneles se desmontan para limpieza y acceso; filtros requieren seguimiento de resistencia; rodamientos estándar de ventiladores indicados como 200,000 h L50. Intervalo general: `NOT PUBLISHED` | Candidato de mayor flexibilidad DX/agua helada; exige salida de AHUBuilder y matching coil/condensing unit o plant water |
| Trane Quantum CLCA | AHU central modular CLCA; ventilador centrífugo doble ancho/doble entrada; aspas forward/backward/aerofoil; filtros, compuertas y bobinas opcionales | Manual indica condiciones de carga de refrigeración 1,000–65,000 CFM nominales; tamaños de carcasa 003–095 | ESP/TSP aparecen como campos de placa, sin valores de familia: `NOT PUBLISHED` | IOM incluye tubería de bobina de refrigerante DX (PDF p.19) y verificaciones de tubería de agua (PDF p.45). Configuración real debe leerse de placa/orden de equipo | Campo tensión figura en placa (PDF p.6), valor: `NOT PUBLISHED` | Campo L×W×H figura en placa, valor por unidad: `NOT PUBLISHED` | Plan recomendado: semanal, mensual, cada 3–6 meses y anual (PDF pp.24–25; paginación impresa del manual pp.21–22). Filtros: resistencias máximas orientativas 130 Pa panel, 260 Pa bolsa, 500 Pa alta eficiencia (PDF p.26) | Manual útil para mantenimiento e instalación; no sustituye catálogo de selección ni placa de unidad |
| FB (Bohn) | FB030–FB200; horizontal/vertical en descripción general; ventilador centrífugo doble oído, transmisión por banda; EC opcional; doble pared con PU 25 mm | Tabla imperial: nominal 1,000–8,500 CFM; tabla SI: FB200 aparece como 8,000 CFM nominal. `FB200` difiere entre p.3 y p.4; caudal real p.4 = 7,941 CFM | EC se anuncia hasta 900 Pa disponibles; **ESP por modelo/unidad: NOT PUBLISHED**. Curvas p.17–18 son del ventilador, no una garantía de ESP de la unidad completa | Cu/Al; agua helada publicada con 7/12°C; serpentín de agua caliente. Refrigerante R aparece `currently not available` en nomenclatura p.5; no considerarlo como opción DX disponible sin confirmación escrita | 220V/3ph/60Hz; 460V/3ph/60Hz; 380V/3ph/50Hz; EC 380–480V/50–60Hz y 220V/50–60Hz según código/modelo | Tabla por modelo p.6 con A×B×C, H1/H2 y pesos; ver detalle de modelos abajo. Variantes y disposición afectan dimensiones | Filtros desechables MERV8; paneles desmontables y bastidores accesibles. Intervalos: `NOT PUBLISHED` | Candidato de agua helada con tablas numéricas detalladas. Confirmar FB200 airflow inconsistency y disponibilidad local/actual |
| YORK YMA | AHU custom, simple/doble deck, interior/exterior, modular/site-assembled; mixing box, filtros, recuperación, humidificación, serpentín, control | 0.25–50 m³/s (≈530–105,944 CFM convertidos) | Presión estática total hasta 2,000 Pa, según página 82; no declarada como ESP externo de una selección concreta | Medio de serpentín de enfriamiento: `NOT PUBLISHED` en p.82 | `NOT PUBLISHED` | Incrementos de fabricación 40 mm alto / 50 mm ancho; dimensiones exactas: `NOT PUBLISHED` | Opciones de filtro/servicio descritas de forma general; intervalos: `NOT PUBLISHED` | Candidato custom, datos incompletos hasta selección de fábrica |
| YORK YMA-C | AHU higiénica para hospital, laboratorio, clean room y aplicaciones estériles | 0.8–60 m³/s (≈1,695–127,133 CFM convertidos) | `NOT PUBLISHED` | Medio/capacidad de serpentín: `NOT PUBLISHED` en p.83 | `NOT PUBLISHED` | `NOT PUBLISHED` | `NOT PUBLISHED` | No priorizar para una zona comercial ordinaria salvo requisito higiénico específico; necesita selección detallada |
| YORK YMB / YMBS / YMBD | AHU modular fixed-aspect-ratio; YMBS interior / YMBD exterior; 12 tamaños; opciones de filtración G4–F9, recuperación y controles | Resumen p.84: 1,000–100,000 m³/h; tabla p.85 llega a 106,000 m³/h. La contradicción debe aclararla YORK | ESP: `NOT PUBLISHED` | Cooler agua/glicol/freón y calentador agua/vapor/glicol/eléctrico expresamente indicados en p.84; rendimiento por serpentín: `NOT PUBLISHED` | `NOT PUBLISHED` | p.85 publica anchura y alturas H1/H2 por tamaño; longitud completa `NOT PUBLISHED` sin configuración | Filtros y módulos de servicio publicados; intervalos: `NOT PUBLISHED` | Candidato modular si se obtiene selección del fabricante; la opción freón no equivale a una selección DX completa |
| YORK YPS | AHU modular suspendida/de techo, 4 tamaños | 500–5,100 m³/h (≈294–3,001 CFM convertidos) | ESP: `NOT PUBLISHED` | Cooler agua/glicol/freón; calentador agua/vapor/glicol/eléctrico; capacidad por selección: `NOT PUBLISHED` | `NOT PUBLISHED` | p.85: tamaños con ancho 760/1,070 mm y alturas 395/525 mm; largo: `NOT PUBLISHED` | Filtros G4/F5/F7/F9 y opciones de recuperación; intervalos: `NOT PUBLISHED` | Puede ser interesante por formato suspendido, pero solo si su CFM y prestaciones reales cubren la zona |

### 4.2 Detalle de capacidades y dimensiones — YORK YAH

La tabla de p.4 publica estos valores nominales. Capacidad de enfriamiento en kW; las parejas de presión corresponden a serpentín de 4/6 filas. Las capacidades de enfriamiento se presentan por condición de retorno y aire fresco, y no se deben mezclar entre sí.

| Modelo | Caudal m³/h | Capacidad frío retorno 4/6 filas (kW) | Capacidad frío aire fresco 4/6 filas (kW) | Presión total externa nominal 4/6 filas (Pa) | Motor kW | Dimensiones L×W×H (mm) | Peso envío 4/6 filas (kg) |
|---|---:|---:|---:|---:|---:|---:|---:|
| YAH1.5B | 1,500 | 8.2 / 11.5 | 18.5 / 24.2 | 235 / 180 | 0.55 | 860×850×417 | 90 / 94 |
| YAH02B | 2,000 | 11.5 / 15.1 | 24.4 / 31.7 | 250 / 200 | 0.55 | 860×935×417 | 97 / 103 |
| YAH03B | 3,000 | 17.4 / 22.6 | 36.1 / 47.4 | 255 / 200 | 1.10 | 860×1,360×417 | 132 / 140 |
| YAH04B | 4,000 | 22.5 / 30.7 | 50.5 / 65.0 | 230 / 170 | 1.10 | 860×1,600×417 | 155 / 165 |
| YAH05B | 5,000 | 27.8 / 38.6 | 63.1 / 80.1 | 305 / 250 | 1.50 | 940×1,500×508 | 171 / 183 |
| YAH06B | 6,000 | 34.1 / 44.1 | 69.4 / 99.6 | 320 / 265 | 2.20 | 940×1,750×508 | 193 / 208 |
| YAH08B | 8,000 | 47.1 / 60.2 | 96.7 / 134.0 | 335 / 275 | 3.00 | 980×2,250×508 | 237 / 256 |
| YAH10B | 10,000 | 59.0 / 78.0 | 124.9 / 170.0 | 340 / 280 | 3.00 | 1,100×1,850×736 | 264 / 292 |
| YAH12B | 12,000 | 73.1 / 88.9 | 147.3 / 198.8 | 330 / 275 | 3.00 | 1,150×2,150×736 | 321 / 355 |
| YAH15B | 15,000 | 94.8 / 115.3 | 191.7 / 252.2 | 335 / 275 | 4.00 | 1,170×2,625×736 | 377 / 419 |

**Condiciones publicadas (YAH p.4):** retorno para enfriamiento 27°C DB / 19.5°C WB y agua helada 7/12°C; aire fresco para enfriamiento 35°C DB / 28°C WB y agua helada 7/12°C; calentamiento de retorno 21°C DB y agua caliente 60/50°C; calentamiento de aire fresco 7°C DB y agua caliente 60/50°C. La presión externa total, según nota de p.4, es suma de presión de velocidad y estática a la descarga, excluyendo la caída de presión a través de la unidad. **No es ESP.** La página 8–9 contiene tablas con capacidad total/sensible, caudal de agua y caída de presión por serpentín; p.10 contiene tabla de calefacción por agua caliente. La altitud de referencia es 5 m; el catálogo publica factores de corrección para altitudes mayores.

### 4.3 Detalle de serpentín — YORK YSM

- p.3: 40 tamaños estándar; caudal 1,200–99,180 m³/h; máximo ESP 1,000 Pa; diseño modular de 95 mm; panel doble pared 25 o 50 mm.
- p.6: criterios de velocidad frontal: enfriamiento máximo 2.5 m/s; alta carga latente (SHF <0.50) máximo 2.4 m/s; con eliminador de gotas máximo 3 m/s; calefacción máximo 4 m/s; filtro máximo 3.5 m/s.
- p.11: bobinas de enfriamiento/calefacción en tubo de cobre y aleta de aluminio; bandeja `Dry Drain Pan`; serpentín sometido a prueba 30 bar, presión máxima de trabajo indicada 15 bar.
- p.12: tabla de capacidad de enfriamiento con agua 7/12°C, 4/6/8 filas, 2.5 m/s y bobina Cu/Al 10 FPI. El catálogo advierte que cambia la capacidad según circuitado y que la tabla es solo de referencia.
- p.13: tabla de calefacción con agua 60/50°C, 1/2/4 filas, velocidad frontal 2.5 m/s, bobina Cu/Al 12 FPI; también advierte que el circuito cambia la capacidad.
- Voltaje, dimensiones de una unidad específica y mantenimiento por intervalo: `NOT PUBLISHED` en los datos de familia revisados.

### 4.4 Detalle de capacidades y electricidad — FB

| Modelo | CFM nominal publicado | Capacidad frío total/sensible (kW, tabla SI p.3) | Motor estándar (HP) | Dimensiones A×B×C (mm, p.6) | Peso (kg, p.6) |
|---|---:|---:|---:|---:|---:|
| FB030 | 1,000 | 10.5 / 5.9 | 1.0 | 570×1,800×800 | 160 |
| FB040 | 1,500 | 10.6 / 6.3 | 1.0 | 620×1,800×880 | 180 |
| FB050 | 2,000 | 17.2 / 9.7 | 1.5 | 720×1,800×1,080 | 220 |
| FB075 | 3,000 | 26.6 / 15.0 | 2.0 | 820×1,900×1,200 | 270 |
| FB100 | 4,500 | 48.1 / 27.6 | 3.0 | 870×1,900×1,450 | 330 |
| FB150 | 6,000 | 72.0 / 41.2 | 5.0 | 1,050×1,900×1,750 | 480 |
| FB200 | 8,000 (p.3 SI) / 8,500 (p.4 imperial) | 92.2 / 55.1 | 7.5 | 1,200×1,900×2,100 | 620 |

Las capacidades p.3 corresponden a las condiciones de entrada publicadas en la misma tabla (25°C DB / 60% RH para la primera condición de comparación, con otras condiciones tabuladas en p.7–9). La tabla p.4 muestra caudal real y capacidades en unidades imperiales; el FB200 presenta nominal 8,500 CFM y caudal real 7,941 CFM. **No resolver la discrepancia 8,000/8,500 CFM con una suposición:** solicitar confirmación de la revisión/configuración actual. Los voltajes estándar de motor y corrientes se tabulan en pp.3–4 por modelo: 220V/60Hz/3f, 460V/60Hz/3f, 380V/50Hz/3f; EC 380–480V/50–60Hz/3f, con potencia/corriente de motor específica. p.5 indica, además, códigos eléctricos EC de 380–460V y 220V. Las dimensiones incluyen subdimensiones H1/H2 y L1/L2 en p.6, dependientes de configuración UMC/UMP.

## 5. Compatibilidad del sistema: DX frente a agua helada

| Familia | DX publicado | Agua helada publicada | Requisitos adicionales antes de seleccionar |
|---|---|---|---|
| Carrier 39M | **Sí.** Bobina DX, circuitos, TXV y configuración de circuitado p.17 | **Sí**, bobinas de agua y selección mediante AHUBuilder | Para DX: seleccionar unidad condensadora, refrigerante, circuitos, carga mínima por circuito, TXV, solenoides si aplican, tuberías, longitud/elevación, prueba de presión, evacuación, carga y control. Para agua helada: temperaturas de suministro/retorno, caudal, ΔP, bomba, válvula de control, balanceo, drenaje de condensado y chiller disponible. AHUBuilder debe entregar capacidad/coil/fan data. |
| YORK YAH | `NOT PUBLISHED` | **Sí**, tablas p.8–9; agua 7/12°C | Chiller, circuito hidráulico, caudal y ΔP por serpentín, válvula de control, colador, purga/venteo, bomba, aislamiento, bandeja y drenaje; confirmar condiciones de diseño de aire. |
| YORK YSM | `NOT PUBLISHED` | **Sí**, tablas p.12–13; agua helada 7/12°C y caliente 60/50°C | Selección de filas/circuitado con YORK; chiller/bomba, caudales y ΔP, válvulas y balanceo. La tabla de capacidad es orientativa según el catálogo. |
| FB | Opción R declarada `currently not available` p.5 | **Sí**, p.3–4 y p.9–10; agua helada 7/12°C | Tratar solo como agua helada hasta confirmación comercial de R/DX. Chiller, bomba, caudal y ΔP, válvula, strainer, purga, aislamiento y drenaje. Confirmar ventilador/ESP del modelo completo. |
| YORK YMB/YPS | **Opción freón listada** p.84–85, pero rendimiento/modelo no publicado | **Opción agua/glicol listada** p.84–85 | Solicitar selección certificada del tamaño y coil, capacidades totales/sensibles, caudal, ΔP, circuitado y fan curve/ESP. Para freón: seleccionar y hacer match con condensadora/TXV y especificar refrigerante/line set. Para agua: chiller/bomba/hidráulica. |
| YORK YMA / YMA-C | `NOT PUBLISHED` | `NOT PUBLISHED` en las páginas consultadas | Solicitar a YORK tipo de medio de coil, capacidad, caudal, ΔP, ESP, voltaje y dimensiones en la configuración propuesta. YMA-C solo se justifica con requerimiento higiénico. |
| Trane CLCA | IOM incluye instrucciones de conexión de bobina de refrigerante p.19–20 | IOM incluye verificaciones de bobina de agua p.45 | El manual no indica cuál opción corresponde a una unidad concreta. Obtener selección Trane, placa, coil schedule y matching con condensadora o planta de agua helada. |

## 6. Selección de difusores y rejillas

La matriz completa está en `DIFFUSER_CATALOG_MATRIX_REV00.csv`. Se verificaron tablas de Laminaire para varias familias. La nomenclatura `CFM`, `FPM`, `THROW`, `NC`, `SP`, `PT`, `Pv` se mantiene como aparece en el catálogo. Cuando el catálogo no identifica la unidad de presión se señala expresamente como no especificada; no se presupone que sea in.w.g.

### Observaciones de control

- **L-JS:** tabla por patrón 1W/2W/3W/4W. Para la tabla 1W p.7: tamaños nominales 6×6 a 24×24 in, neck velocity 100–900 FPM, CFM total 20–3,160, throw 7–92 ft, NC de `-` (nota del catálogo: menos de 20 dB NC) hasta 50, presión total tabulada 0.005–0.350 (unidad no indicada en tabla). El submittal p.4 representa el tamaño listado y una dimensión de cara de tamaño listado +3 in; confirmar tamaño nominal/neck en el plano de instalación. El fabricante indica disponibilidad 1-way para la tabla 1W.
- **L-AV:** tabla 1W p.18, tamaños 6×6 a 12×24 in, neck velocity 400–700 FPM, caudal tabulado 100–1,400 CFM, throw 8–50 ft, NC 18–38 y presión total 0.042–0.161 (unidad no indicada en la tabla). Consultar submittal específico para cotas de cara.
- **L-DR1000:** tabla p.98 define presión total en pulgadas de H₂O, neck nominal 6–14 in, caudal 37–1,040 CFM, throw 3–18 ft, NC `<20` a 40. La tabla de dimensiones también publica X/Y/Z/W y número de conos.
- **L-SP:** difusor redondo de inyección directa/spot, con abertura de ducto y geometría dimensional p.103; el desempeño p.104 tabula CFM, presión estática (in.w.g.), NC y throw por tamaño/posición. Debe elegirse por el CFM terminal real y no por área.
- **L-SD:** slot linear. En p.118, serie L-SD-7702, ranura 1/2 in, 1–8 slots; la tabla publica airflow, static pressure in. w.g., NC, horizontal y vertical throw. El airflow se presenta por longitud; se debe conocer longitud real y número de slots.
- **L-1100-A / L-1200-A / L-1300-A / L-TD:** tablas de desempeño p.160, 163, 166 y 169, con CFM, velocidad de cuello, presión, throw y NC según modelo. L-TD indica módulo 24×24 y entradas redondas de 6–14 in.
- **L-ED1 / L-A2:** tablas de neck size 6–14 in y CFM, Pt, throw y NC en pp.174–175 y 180. En esas tablas los símbolos Pv/Pt no muestran unidades; no convertir ni comparar con otros catálogos sin aclaración del fabricante.
- **L-FL:** difusor perforado de flujo laminar; p.184 publica paneles de 12×12, 24×24 y 48×24 in, entradas redondas de 8/10/12 in y tablas de caudal/presión/NC. Throw: `NOT PUBLISHED`.
- **L-RD:** difusor rotacional; p.201 publica neck sizes 6–14 in, CFM 76–1,038, throw, NC y presión; velocity pressure está expresada en in H₂O.
- **L-CL:** la tabla p.30–32 existe, pero los números de la imagen están comprimidos y no se pueden transcribir con fiabilidad en esta revisión. Se registra como tabla publicada no transcrita, no como dato inexistente.
- **L-PC1-DR:** la página p.193 presenta una discrepancia de identificación: el título vertical dice L-PC1-DR, pero el encabezado de la tabla indica `L-PR & L-PR-CL flush, round neck`. No atribuir esos valores al L-PC1-DR hasta aclaración de Laminaire.

**No se puede emparejar ningún difusor con la zona en REV00:** el CFM terminal y la cantidad de terminales son `NOT PUBLISHED`. No se selecciona un difusor por m² de recinto.

## 7. Exclusiones explícitas

- **YORK YMC2:** chiller centrífugo magnético, 165–1,000 TR (guía de ingeniería); no es UMA.
- **Trane CGAM:** chiller enfriado por aire con compresores scroll, 20–130 nominal tons; no es UMA.
- **ANSI/AHRI 550/590-2023:** estándar para rating de chillers y heat pumps; no es equipo.
- **Manual ARI del técnico en refrigeración:** material de referencia escaneado; no es catálogo de producto ni fuente de selección AHU.
- **Koolair Serie 20.2:** rejillas de retorno/puerta/toma y expulsión; no sustituye un difusor de suministro.

## 8. Datos que impiden cerrar selección

Los faltantes se registran uno por uno en `CATALOG_DATA_GAPS_REV00.csv`. El mínimo paquete requerido antes de elegir la UMA es:

1. Zona y recinto claramente identificados, geometría/cotas, altura de techo y condiciones arquitectónicas.
2. Carga de enfriamiento **total y sensible** de la zona con condiciones de diseño y método de cálculo trazable.
3. CFM de impulsión de diseño y CFM terminal de cada difusor; fracción de aire exterior y criterio de ventilación.
4. Psicrometría interior/exterior (DB/WB o DB/RH), altitud y temperatura de suministro.
5. Cálculo de ESP de ductos, accesorios, filtros, serpentín, compuertas y terminales al caudal de diseño.
6. Arquitectura definida: agua helada disponible (temperaturas/caudal/ΔP/chiller/bomba) o DX (unidad condensadora/refrigerante/circuitos/TXV/longitudes/elevación).
7. Alimentación eléctrica real, espacio/clearances, acceso de mantenimiento, ruido permitido y estrategia de control.

### Nota sobre el XLSX

`Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` incluye una hoja de entradas para un `Local comercial de prueba` en Washington, D.C. y un ejemplo de techo de 1,200 ft² con 4,300.8 Btu/h. El dashboard refleja un único ejemplo listo y múltiples datos pendientes. Estos valores no identifican el proyecto Second Floor de los planos recibidos; por tanto, se excluyen de cualquier cálculo o selección de esta auditoría.

## 9. Recomendación de siguiente etapa

Emitir una hoja de datos de una sola zona con las entradas indicadas en la sección 8. Con esa base:

1. Determinar CFM y condiciones de aire de suministro a partir de carga sensible/total y ventilación.
2. Calcular ESP externo del sistema y seleccionar ventilador/UMA a ese punto.
3. Solicitar para Carrier 39M la salida de AHUBuilder; para YORK YAH/YSM/YMB/YPS, la selección oficial del modelo/coil; para FB, confirmación de revisión, disponibilidad R/DX y selección de ventilador.
4. Asignar CFM terminal y seleccionar difusores desde tablas publicadas; verificar throw, NC, presión, patrón de descarga y ajuste de balanceo.

**Conclusión REV00:** matriz de candidatos documentales preparada; selección técnica final pendiente de los datos de diseño de la zona.
