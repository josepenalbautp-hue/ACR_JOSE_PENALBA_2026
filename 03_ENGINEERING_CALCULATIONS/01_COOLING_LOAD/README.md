# 01 — Cooling Load Calculation

**Objetivo:** calcular la carga de enfriamiento de la zona seleccionada en GROUND FLOOR, en unidades IP (ft, in, °F, Btu/h, CFM).

## Estructura de trabajo
- `INPUTS_ROOM_BY_ROOM.xlsx`: geometría, uso, orientación, envolvente, vidrio, ocupación, iluminación, equipos, ventilación e infiltración por recinto.
- `LOAD_CALCULATION_REV00.xlsx`: copia de trabajo del libro maestro, nunca sobrescribir el original.
- `ROOM_LOAD_SUMMARY.csv`: resumen de carga sensible, latente y total por recinto.
- `ASSUMPTIONS.md`: supuestos aprobados, fuente y estado.

## Desglose mínimo
1. Transmisión por muros, techo/cielo, piso y particiones según condición real de adyacencia.
2. Ganancia solar por acristalamiento y orientación; sombreado y hora de diseño.
3. Personas: sensible y latente según actividad/ocupación.
4. Iluminación y equipos: potencia real o supuesto documentado, factor de uso y horario.
5. Aire exterior/infiltración: caudal y cargas sensible/latente.
6. Diversidad/horarios solo cuando estén justificados.

## Controles
- Unidades coherentes; no mezclar ft² con m² ni Btu/h con tonR sin conversión.
- Separar cargas sensible y latente.
- No duplicar ventilación e infiltración.
- La carga de cubierta solo aplica según exposición real del recinto.
- No usar la proporción de área para sustituir el cálculo por recinto.

**Salida requerida:** `Qs`, `Ql`, `Qt`, `CFM` requerido por recinto y `TR = Qt/12,000`.