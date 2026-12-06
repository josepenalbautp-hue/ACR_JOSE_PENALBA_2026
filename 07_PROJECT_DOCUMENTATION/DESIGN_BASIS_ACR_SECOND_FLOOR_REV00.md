# DESIGN BASIS — ACR SECOND FLOOR ZONE — REV00

**Proyecto:** ACR José Peñalba 2026  
**Institución:** Universidad Tecnológica de Panamá, Centro Regional de Azuero  
**Asignatura:** Aire Acondicionado y Refrigeración  
**Profesor:** Marcelo Coronado  
**Responsable:** José Peñalba  
**Fecha:** 2026-12-06  
**Revisión:** REV00  
**Rama única:** `main`  
**Estado:** Alcance corregido; base de diseño incompleta; no es memoria de cálculo final.

## 0.1 Datos del sitio confirmados por el estudiante — 2026-12-06

| Parámetro | Estado | Base |
|---|---|---|
| Uso general del edificio | **HOTEL — confirmado por el estudiante** | Confirmación directa del estudiante |
| Provincia | **LOS SANTOS, AZUERO, PANAMÁ — confirmada** | Confirmación directa del estudiante |
| Municipio y corregimiento | PENDIENTE | No informado |
| Dirección, coordenadas y altitud | PENDIENTE | No informadas |
| Uso oficial de cada recinto de SECOND FLOOR | PENDIENTE DE RECONCILIACIÓN | La planta muestra camas, aparatos sanitarios, circulación y escaleras, pero no contiene rótulos de recintos |

La clasificación visual de los espacios como habitaciones de huéspedes, baños, circulación, escaleras o espacios técnicos es preliminar hasta confirmar cada uso. La provincia permite identificar estaciones ETESA candidatas en Los Santos, pero no basta para fijar una estación, altitud ni condición meteorológica definitiva.

## 1. Alcance obligatorio

La planta seleccionada para la tarea es **SECOND FLOOR**.

Fuente arquitectónica vigente:
`02_EXPORTACIONES/PDF/SECOND_FLOOR_PLAN_REV02.pdf`

Fuentes CAD a contrastar:
- `00_ORIGINALES_NO_MODIFICAR/ACC José Peñalba.dwg` — preservar intacto.
- `02_EXPORTACIONES/DXF/ACR_Jose_Penalba_REV00.dxf` — exportación existente; verificar que corresponda a la misma revisión arquitectónica que el PDF.

**GROUND FLOOR no forma parte del alcance de diseño.** El PDF Ground Floor fue adjuntado accidentalmente en el RAR y se inspeccionó por error. Sus observaciones visuales no se deben trasladar a SECOND FLOOR. La imagen `02_EXPORTACIONES/IMAGES/full_building.png` que se guardó a partir de aquella lámina puede mantenerse como registro de la equivocación, pero no debe usarse para extraer áreas, recintos ni dimensiones del segundo piso.

## 2. Interpretación de “una zona”

El profesor solicita el diseño de una zona del proyecto. La recomendación recibida consiste en trabajar una planta por ser un alcance manejable, decidir si se acondicionan los pasillos, ubicar una UMA/cuarto de máquinas, trazar ductos y difusores, calcular carga y analizar psicrometría.

Para evitar una confusión técnica:
- **Área de servicio del sistema:** superficie del segundo piso que será atendida por el sistema seleccionado.
- **Zona térmica/control:** conjunto de espacios que comparten condiciones de diseño y control compatibles.

No se debe asumir que todo el segundo piso es una única zona de control si hay usos, horarios u orientaciones incompatibles. El diseño puede tratar la planta como un sistema de piso que atiende varios recintos terminales, si el proyecto académico lo permite. La propuesta de dejar pasillos sin acondicionar es una hipótesis inicial, no un dato aprobado; se debe registrar la razón y revisar ventilación/transferencia de aire desde recintos adyacentes.

## 3. Criterios ya indicados por el estudiante

- La entrega y los planos se prepararán en inglés.
- Unidades de cálculo IP: ft, in, °F, Btu/h, CFM e in.w.g., después de confirmar las unidades geométricas reales del DWG.
- Periodo crítico indicado: abril.
- Hora pico indicada: 15:00.
- Método inicial de dimensionamiento de ductos: igual fricción; el Ocean HVAC Ductulator será herramienta de apoyo, no sustituto del balance de pérdidas.
- Preferencia del profesor: YORK / Johnson Controls cuando exista catálogo adecuado.
- Se permite utilizar cualquier catálogo facilitado en clase si el uso se justifica técnicamente.
- Carta psicrométrica de referencia: Venmar CES Imperial 11×17.

## 4. Reglas de diseño

1. Confirmar dimensiones, áreas, altura, orientación, ventanas y condiciones de adyacencia desde DWG/DXF y cotas verificables.
2. Identificar el uso real de cada recinto antes de asignar ocupación, cargas internas y ventilación.
3. Excluir pasillos inicialmente solo si se justifica su no acondicionamiento y se comprueba el impacto sobre presiones/transferencia de aire.
4. Calcular conducción, solar, personas, iluminación, equipos, ventilación e infiltración sin omisiones ni doble conteo.
5. Separar carga sensible, latente y total en cada recinto.
6. Obtener el caudal de suministro a partir de carga sensible y condiciones del aire; no usar reparto proporcional al área como sustituto de cálculo.
7. Trazar proceso psicrométrico con estados exterior, retorno, mezcla, salida del serpentín y suministro cuando aplique.
8. Dimensionar cada ducto con el caudal acumulado del tramo, igual fricción inicial, pérdidas de accesorios, velocidad, ruido y ESP.
9. Seleccionar difusores según CFM, throw, drop, NC, presión, cuello, altura de techo y distribución.
10. Seleccionar UMA por capacidad total/sensible, CFM, OA, serpentín, ESP, filtros, drenaje, potencia y espacio de mantenimiento.
11. Documentar todas las hipótesis, fuentes y revisiones.

## 5. Condiciones climáticas

Abril a las 15:00 es una condición indicada por el estudiante/profesor como periodo crítico de análisis. El hotel está confirmado en la provincia de Los Santos, Azuero; aún falta el municipio/corregimiento y la altitud. No se debe considerar validada sin:
- ubicación exacta del edificio;
- estación meteorológica ETESA aplicable;
- DB/RH o DB/WB coincidentes;
- radiación solar por orientación y fecha;
- definición de hora solar/estándar;
- presión barométrica/altitud para psicrometría.

No utilizar datos climáticos de Washington, D.C. que aparecen en el Excel demostrativo.

## 6. Excel maestro

Libro de referencia:
`04_STANDARDS_AND_REGULATIONS/EXCEL/Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx`

Este libro se conserva como original y base de automatización. Se detectaron valores de demostración de Washington, D.C. y una fila demostrativa de cubierta de 1,200 ft²; no son datos del proyecto. Se requiere completar la auditoría de fórmulas/datasets y crear una copia de trabajo específica SECOND FLOOR antes de introducir entradas del edificio.

## 7. Catálogos disponibles

Manejadoras:
- `CATALOGO-Unidad-manejadora-de-aire-CLCA-SVX01-EM-10062023.pdf`
- `Catalogo-MANEJADORAS DE AIRE GENERAL.pdf`
- `UMA CARRIER.pdf`

Difusores/rejillas:
- `Catalgo_rejillas.pdf`
- `Catalogo-comercial-rejillas-difusores-HVAC-2025.pdf`

Los catálogos YORK YMC2 localizados son de chillers centrífugos; no acreditan selección de una manejadora. Se pueden usar como contexto de una planta de agua helada solo si el sistema queda definido y se dispone además del catálogo de manejadora/serpentín compatible. No hay obligación de escoger un YORK si no se dispone de un equipo apropiado.

## 8. Datos bloqueantes

| Parámetro | Estado |
|---|---|
| Provincia del edificio | Los Santos, Azuero, Panamá — CONFIRMADA por el estudiante |
| Municipio/corregimiento/dirección/coord. y altitud exactas | PENDIENTE |
| Unidades geométricas reales de DWG ACR | PENDIENTE |
| Correspondencia DWG/DXF/PDF SECOND FLOOR | PENDIENTE |
| Room schedule / nombres y uso específico de cada recinto | PENDIENTE; uso general hotel confirmado |
| Área y dimensiones de cada recinto | PENDIENTE |
| Altura de piso/techo y espacios de plafón | PENDIENTE |
| Orientación norte y fachadas expuestas | PENDIENTE |
| Tipo de vidrio, U-factor, SHGC y sombreado | PENDIENTE |
| Materiales/U-values de muros, techo y losas | PENDIENTE |
| Ocupación y horarios hoteleros por recinto | PENDIENTE |
| Alumbrado y cargas de equipo | PENDIENTE |
| Ventilación exterior por uso | PENDIENTE |
| Temperatura/humedad interiores definitivas | PENDIENTE |
| Arquitectura de sistema: DX o agua helada | PENDIENTE |
| Ubicación de UMA y espacios de mantenimiento | PENDIENTE |

## 9. Progreso controlado

La revisión de Ground Floor no cuenta como auditoría arquitectónica válida porque fue la planta equivocada. La inspección del Excel maestro sí sigue siendo útil.

**Avance global revisado: 12 %.**
- Repositorio, estructura y control de alcance: 10 puntos completados.
- Inspección preliminar del Excel maestro: 1 punto reconocido.
- Primer hito parcial CAD (1 punto): inventario de capas/bloques/entidades de SECOND FLOOR y extracción de 35 celdas candidatas incorporados a CSV; este crédito cubre únicamente el levantamiento inicial, no convierte las áreas u² a unidades reales ni aprueba usos/recintos.
- Carga, psicrometría, ductos, difusores, UMA y PDF final: 0 puntos.

No aumentar el porcentaje por emitir prompts, leer nombres de archivos o preparar herramientas; solo por resultados técnicos verificables.
