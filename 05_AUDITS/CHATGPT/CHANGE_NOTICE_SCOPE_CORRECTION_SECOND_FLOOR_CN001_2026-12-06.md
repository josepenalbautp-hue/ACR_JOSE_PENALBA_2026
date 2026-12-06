# CHANGE NOTICE — CORRECCIÓN DE PLANTA DE DISEÑO

**Fecha:** 2026-12-06  
**Proyecto:** ACR José Peñalba 2026  
**Revisión:** CN-001  
**Rama:** main  
**Estado:** CORREGIDO DOCUMENTALMENTE; inventario SECOND FLOOR pendiente.

## 1. Error identificado

El estudiante confirmó que la planta que debe diseñarse para la entrega de Aire Acondicionado y Refrigeración es **SECOND FLOOR**, no GROUND FLOOR.

El RAR adjuntado en el turno anterior contenía:
- `GROUND_FLOOR_PLAN_REV02.pdf` — archivo equivocado para este alcance.
- `Commercial_Cooling_Load_Automation_Chapter6_Master.xlsx` — libro maestro correcto como recurso de cálculo, sujeto a auditoría.

## 2. Alcance vigente

- Plano correcto: `02_EXPORTACIONES/PDF/SECOND_FLOOR_PLAN_REV02.pdf`.
- Plano equivocado excluido: `02_EXPORTACIONES/PDF/GROUND_FLOOR_PLAN_REV02.pdf`.
- Zona solicitada: una zona/sistema de servicio del segundo piso; la cantidad de zonas de control se debe determinar según compatibilidad de uso y cargas.
- Pasillos: hipótesis inicial de no acondicionarlos, pendiente de justificar.
- UMA/cuarto mecánico: ubicación por definir en SECOND FLOOR con dimensiones y claros de mantenimiento verificados.
- Todo el documento técnico y rotulado gráfico en inglés.

## 3. Acciones de corrección efectuadas

1. Se creó `PROMPTS_MULTIAGENT_ACR_SECOND_FLOOR_REV02.md` como instrucción vigente para Claude principal, tres auxiliares, Copilot, Gemini, Grok y AutoCAD Assistant.
2. Los prompts previos de Ground Floor fueron marcados como SUPERSEDED; no borrarlos para conservar el historial.
3. El antiguo informe de inspección Ground Floor se conserva con un aviso que invalida sus observaciones arquitectónicas. La auditoría del Excel se mantiene porque el archivo maestro no cambió.
4. Se creó la base de diseño `DESIGN_BASIS_ACR_SECOND_FLOOR_REV00.md`.
5. Se actualizó la carpeta `08_DELIVERABLES/2026-12-06/` para que el PDF único corresponda a SECOND FLOOR.
6. No se modificó el DWG/DXF original ni el Excel maestro.

## 4. Efecto en el progreso

La inspección visual de GROUND FLOOR no cuenta como avance de auditoría arquitectónica para la entrega final. Se mantiene solo el progreso de estructura documental (10 puntos) y se reconoce 1 punto por la inspección preliminar del Excel maestro, que sí es reutilizable.

**Avance global corregido: 11 %.**

La revisión del PDF SECOND FLOOR debe realizarse antes de reportar cualquier área, recinto, dimensión o topología HVAC.
