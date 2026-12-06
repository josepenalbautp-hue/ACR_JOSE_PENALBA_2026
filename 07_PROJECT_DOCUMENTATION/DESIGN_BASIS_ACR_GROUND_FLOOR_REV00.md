> **DOCUMENTO SUPERSEDED:** la selección GROUND FLOOR fue un error de archivo. La planta vigente es SECOND FLOOR. Consultar `07_PROJECT_DOCUMENTATION/DESIGN_BASIS_ACR_SECOND_FLOOR_REV00.md`. No usar este archivo como base de diseño.

# DESIGN BASIS — ACR GROUND FLOOR ZONE — REV00

Fecha: 2026-12-06  
Estado: plantilla de base de diseño; no emitir como memoria de cálculo final.

## Decisiones registradas
- Planta de trabajo: GROUND FLOOR, selección final del estudiante.
- Unidades de cálculo y dibujo a emitir: sistema IP (ft, in, °F, Btu/h, CFM), una vez verificada la geometría original.
- Mes/hora de condición crítica indicados por el estudiante: abril, 15:00. Confirmar si corresponde a hora solar/estándar, fecha de diseño y fuente meteorológica antes de fijar factores solares.
- Método de ductos: igual fricción como punto de partida y método usado en clase; comprobar ESP, velocidades, ruido y pérdidas de accesorios.
- Pasillos: no incluir inicialmente como espacios acondicionados, salvo que una necesidad funcional/normativa o una decisión del docente justifique lo contrario.
- Selección de fabricante: preferencia académica por YORK (Johnson Controls), sujeta a disponibilidad de catálogo apropiado.

## Datos que todavía deben confirmarse
| Parámetro | Valor | Estado/fuente |
|---|---|---|
| Ubicación exacta del edificio (ciudad/municipio y país) | PENDIENTE | No asumir que coincide con UTP Azuero |
| Elevación sobre nivel del mar | PENDIENTE | Fuente cartográfica/meteorológica |
| Orientación norte del plano | PENDIENTE | Norte gráfico/cotas |
| Unidades geométricas reales del DWG ACR | PENDIENTE | DIST frente a dimensión conocida |
| Recintos incluidos en la zona | PENDIENTE | Inventario geométrico |
| Temperatura interior de diseño | PENDIENTE | Docente/norma/clase |
| Humedad interior de diseño | PENDIENTE | Docente/norma/clase |
| Ocupación por recinto y horario | PENDIENTE | Programa arquitectónico |
| Iluminación y equipos por recinto | PENDIENTE | Datos/criterio documentado |
| Envolvente: U-values, masa, color, sombreado | PENDIENTE | Construcción/materiales |
| Ventanas: área, orientación, SHGC/U, protección | PENDIENTE | Arquitectura/catálogo |
| Aire exterior requerido | PENDIENTE | RAV y norma de ventilación aplicable |
| Sistema: DX o agua helada | PENDIENTE | Decisión de diseño y catálogo |
| ESP del ventilador | PENDIENTE | Cálculo de pérdidas y catálogo |

## Regla de cierre
No emitir carga numérica, caudal por recinto, puntos psicrométricos, dimensiones de ductos ni capacidad de equipo sin registrar los datos de entrada y sus fuentes. Los valores supuestos deben identificarse como supuestos y no ocultarse como datos medidos.


## Control de rama
Todo el trabajo versionado para esta entrega se mantiene en `main`. No crear ramas de trabajo adicionales ni cambiar de rama para las siguientes revisiones.
