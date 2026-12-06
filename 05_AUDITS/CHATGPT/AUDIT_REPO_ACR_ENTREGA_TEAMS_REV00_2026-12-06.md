> **ARCHIVAL / SUPERSEDED FOR CURRENT DESIGN — DO NOT USE AS THE ACTIVE DESIGN BASIS.**
>
> This REV00 report preserves the initial repository audit and the earlier, incorrect GROUND FLOOR scope decision. Its GROUND FLOOR selection, room/area interpretations, and statements that SECOND FLOOR was only an alternative are obsolete. The student corrected the scope to **SECOND FLOOR** under change notice CN-001. The current controlling documents are:
> - 05_AUDITS/CHATGPT/CHANGE_NOTICE_SCOPE_CORRECTION_SECOND_FLOOR_CN001_2026-12-06.md
> - 07_PROJECT_DOCUMENTATION/DESIGN_BASIS_ACR_SECOND_FLOOR_REV00.md
> - 05_AUDITS/WORK_ORDERS/PROMPTS_MULTIAGENT_ACR_SECOND_FLOOR_REV02.md
>
> Current student-confirmed site data: **hotel, Los Santos Province, Azuero, Panama**. Exact municipality, corregimiento, site address/coordinates, and altitude are still pending. Use this old report only as an audit-history record and for findings explicitly retained by the controlling documents. Do not follow its obsolete GROUND FLOOR instructions.
>
# AUDITORÍA INICIAL — ENTREGA AIRE ACONDICIONADO Y REFRIGERACIÓN

**Proyecto:** ACR José Peñalba 2026  
**Institución:** Universidad Tecnológica de Panamá, Centro Regional de Azuero  
**Asignatura:** Aire Acondicionado y Refrigeración  
**Profesor:** Marcelo Coronado  
**Responsable:** José Peñalba  
**Fecha:** 2026-12-06  
**Revisión:** REV00  
**Estado:** Diagnóstico de repositorio; diseño térmico aún no calculado.

## 1. Estado y avance

**Avance de preparación documental: 10%.** (La posterior inspección preliminar del Excel es un avance separado y parcialmente reutilizable; la inspección de Ground Floor quedó anulada por corrección de alcance.) Se confirmó el acceso al repositorio, se inspeccionó el árbol de `main` y se identificaron el plano arquitectónico PDF/DWG/DXF, el libro maestro de cargas, los módulos de clase, las notas, la carta psicrométrica, el reglamento panameño y catálogos. Este porcentaje no representa avance de ingeniería calculada.

No se aumenta el porcentaje hasta incorporar resultados numéricos verificables, un trazado CAD medido y una selección de equipo sustentada.

## 2. Archivos localizados en GitHub

Repositorio: https://github.com/josepenalbautp-hue/ACR_JOSE_PENALBA_2026  
**Rama única de trabajo: `main`**  
Los archivos de esta revisión fueron integrados directamente en `main` mediante avance rápido (fast-forward). Las siguientes modificaciones se harán exclusivamente sobre `main`.

Archivos principales:
- `00_ORIGINALES_NO_MODIFICAR/ACC José Peñalba.dwg` — dibujo base; no modificar.
- `00_ORIGINALES_NO_MODIFICAR/Aire Aldo.dwg` — referencia académica; no copiar datos de diseño.
- `02_EXPORTACIONES/DXF/ACR_Jose_Penalba_REV00.dxf` — exportación DXF existente.
- `02_EXPORTACIONES/PDF/GROUND_FLOOR_PLAN_REV02.pdf` — planta seleccionada según la instrucción final del estudiante.
- `02_EXPORTACIONES/PDF/SECOND_FLOOR_PLAN_REV02.pdf` — se conserva como alternativa; no es la planta seleccionada actualmente.
- `04_STANDARDS_AND_REGULATIONS/EXCEL/Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` — libro maestro histórico.
- `04_STANDARDS_AND_REGULATIONS/PSYCHROMETRIC CHART/` — cartas psicrométricas imperial y métrica.
- `04_STANDARDS_AND_REGULATIONS/PANAMA_REGULATIONS/RAV-Panama-2013.pdf` — reglamento de aire acondicionado y ventilación de Panamá.
- `04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/` — nueve PDF de módulos/clases.
- `04_STANDARDS_AND_REGULATIONS/CATALOGS/` — catálogos de manejadoras, difusores/rejillas y equipos.
- `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/` — hojas de cálculo y ejemplos auxiliares.

## 3. Decisión de alcance

Se adopta **GROUND FLOOR** como planta de trabajo porque es la última elección explícita del estudiante. La mención anterior de SECOND FLOOR queda registrada como alternativa descartada para esta entrega, pendiente de confirmación si el profesor había asignado expresamente esa planta.

La planta completa no se asumirá automáticamente como una sola zona térmica. La zona debe definirse por recintos con condiciones de uso, cargas y control compatibles. Los pasillos no se incluirán en la carga acondicionada salvo que exista una justificación de diseño.

## 4. Observaciones iniciales

| Código | Prioridad | Sistema | Observación | Estado |
|---|---|---|---|---|
| ACR-001 | ALTA | CAD/unidades | El dato `INSUNITS=1`, `MEASUREMENT=0` y los límites EXTMIN/EXTMAX aportados están asociados a un archivo nombrado DSTF, no está demostrado que correspondan al DWG ACR vigente. La longitud DIST=18.0000 no identifica por sí sola pies, pulgadas o metros. | ABIERTO |
| ACR-002 | ALTA | Zonificación | No existe todavía una delimitación documentada de los recintos que integran la zona ni una decisión final sobre pasillos. | ABIERTO |
| ACR-003 | ALTA | Carga térmica | No se han auditado las dimensiones, orientación, acristalamiento, ocupación, iluminación, equipos ni condiciones de adyacencia de la zona. No puede emitirse una carga numérica defendible. | ABIERTO |
| ACR-004 | ALTA | Distribución de aire | Repartir el caudal total proporcionalmente al área solo es una aproximación bajo densidad de carga uniforme. El caudal definitivo debe derivarse de la carga sensible de cada recinto y de la diferencia de temperatura de suministro. | ABIERTO |
| ACR-005 | ALTA | Selección de equipo | No se puede seleccionar una UMA antes de verificar capacidad total/sensible, caudal, aire exterior, condiciones de serpentín y presión estática externa. El catálogo de chillers YMC2 no es un catálogo de manejadoras. | ABIERTO |
| ACR-006 | MEDIA | Control documental | Se versionaron archivos temporales de bloqueo AutoCAD `.dwl` y `.dwl2` en el repositorio. No deben utilizarse como entregables; se recomienda excluirlos mediante `.gitignore` y no borrarlos mientras AutoCAD tenga el dibujo abierto. | ABIERTO |
| ACR-007 | MEDIA | Presentación | La entrega debe quedar en un solo PDF e incluir memoria, psicrometría, plano de ductos/difusores a escala y selección de UMA con datos de catálogo. | ABIERTO |

## 5. Criterios de cálculo que se aplicarán

1. Calcular la carga recinto por recinto y separar sensible/latente. No aplicar un único W/ft² o BTU/h·ft² a todos los espacios si las condiciones de ocupación y exposición son diferentes.
2. Determinar el aire de suministro desde la carga sensible: `CFM = Qs / (1.08 × (T_room − T_supply))` como aproximación estándar IP; corregir el factor por densidad real cuando sea necesario. La carga total no sustituye a Qs en esta ecuación.
3. La carta psicrométrica debe mostrar estados exterior, interior/retorno, mezcla (cuando haya aire exterior), salida de serpentín y suministro; los puntos y líneas deben corresponder a los valores calculados.
4. Dimensionar cada tramo de ducto con el caudal acumulado que realmente transporta, por igual fricción como método inicial, y comprobar velocidades, pérdidas de accesorios, presión estática disponible, ruido y balance.
5. Seleccionar cada difusor según caudal terminal, throw, caída, NC/ruido, pérdida de presión, altura de techo y geometría del recinto.
6. Seleccionar la UMA por capacidad total y sensible, CFM, condiciones de entrada/salida de serpentín, aire exterior, filtración, ESP, alimentación eléctrica y disponibilidad real en catálogo.

## 6. Unidades y AutoCAD

No se escalará ni se cambiará la geometría del DWG original. Antes de dibujar:
- verificar una dimensión arquitectónica conocida con `DIST` y cotejarla con una cota o dimensión confiable;
- verificar el archivo concreto `ACC José Peñalba.dwg`, no trasladar automáticamente variables de otro DWG;
- confirmar si las unidades geométricas existentes son ft, in o m;
- definir el sistema de dibujo y presentación imperial en una copia de trabajo;
- no usar `INSUNITS` como si reescalara entidades existentes.

## 7. Limitación de acceso

La conexión GitHub permite consultar y versionar archivos confirmados en el repositorio. No equivale a acceso al disco `C:\Users\...`, a la sesión local de Visual Studio Code, al AutoCAD abierto ni al servidor MCP local. Los cambios del usuario se vuelven visibles aquí cuando se confirman y publican en GitHub.

La inspección automatizada del árbol encontró 110 archivos versionados. El campo `size=0` que devolvió inicialmente el endpoint de metadatos no describe el contenido real del árbol.

## 8. Entradas pendientes para cerrar la entrega

- Plano PDF GROUND FLOOR visible a resolución suficiente, junto con DWG/DXF del mismo estado.
- Libro maestro XLSX para examinar fórmulas, hojas y entradas.
- Ubicación real del edificio (ciudad/distrito), para fijar las condiciones exteriores de diseño.
- Condiciones interiores de diseño y horario/ocupación de los recintos, si no aparecen en el material del curso.
- Confirmación del subconjunto de recintos acondicionados y exclusión/inclusión de pasillos.
- Catálogo específico de UMA/air handler si el profesor exige marca YORK; los documentos YMC2 encontrados corresponden a chillers.

## 9. Próxima revisión

La REV01, siempre sobre `main`, debe registrar el inventario arquitectónico de la zona, las unidades confirmadas, áreas y dimensiones por recinto, condiciones de diseño, cargas sensible/latente, CFM por recinto y balance de caudal. No declarar la tarea terminada hasta verificar el PDF final contra las hojas de cálculo y el plano CAD.
