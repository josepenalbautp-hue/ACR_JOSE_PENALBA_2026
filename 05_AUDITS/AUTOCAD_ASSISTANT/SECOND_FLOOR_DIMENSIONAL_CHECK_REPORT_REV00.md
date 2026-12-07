# SECOND_FLOOR_DIMENSIONAL_CHECK_REPORT_REV00

**Proyecto:** ACC José Peñalba  
**Archivo DWG:** `ACC José Peñalba.dwg`  
**Referencia PDF:** `SECOND_FLOOR_PLAN_REV02.pdf`  
**Fecha:** 2026-12-07  
**Estado:** BORRADOR — pendiente de revisión por arquitecto  
**Preparado por:** Auditoría CAD automatizada (Autodesk AI Assistant)  
**Restricción:** El DWG original no fue modificado. No se crearon polilíneas, bloques ni geometría de construcción.

---

## 1. Contexto del dibujo y ambigüedad de unidades

| Parámetro | Valor |
|-----------|-------|
| Nombre del archivo | ACC José Peñalba.dwg |
| Entidades en espacio modelo | 9 124 |
| Capas totales | 23 |
| Bloques definidos | 34 |
| Unidad de longitud (metadatos) | Decimal, escala de inserción: Pulgadas |
| Rango de coordenadas X | 19 u – 270 u |
| Rango de coordenadas Y | 6 u – 80 u |
| Coordenada Z de todas las entidades | 0.0000 |

> ⚠️ **AMBIGÜEDAD DE UNIDADES CONFIRMADA.**  
> Los metadatos del DWG declaran "Pulgadas", pero las coordenadas de geometría abarcan rangos de 17 u (altura de fachada) y 12 u (ancho de fachada). Si 1 u = 1 pulgada, la altura de fachada sería 43 cm — arquitectónicamente imposible. Si 1 u = 1 metro, la altura sería 17 m y el ancho 12 m — plausible para un edificio de varios pisos. La interpretación más probable es **1 u = 1 metro**, pero **esto NO está verificado de forma independiente**. Todas las medidas se expresan como `u` a lo largo de este informe.

---

## 2. Identificación y aislamiento del Segundo Piso

El dibujo contiene **seis clusters de planta idénticos** dispuestos horizontalmente con separaciones de ~52 u en X:

| Cluster | X fachada izquierda | Bloques de cama presentes |
|---------|--------------------|-----------------------------|
| F1 | 23.0119 | Ninguno |
| F2 | 69.0135 | Ninguno |
| F3 | 121.2359 | Ninguno |
| **F4** | **171.0027** | **CAMA1.5 ×2, CAMA1B ×1, CAMA ×5** |
| **F5** | **213.5901** | **CAMA1.5 ×2, CAMA1B ×1, CAMA ×5** |
| F6 | 262.9495 | Ninguno |

**Criterio de aislamiento:** Los 8 bloques de cama del informe previo se distribuyen exclusivamente en F4 (4 bloques) y F5 (4 bloques). Estos dos clusters constituyen el **Segundo Piso** (dos unidades estructurales o alas del mismo nivel). F4 y F5 son geométricamente idénticos (confirmado por longitudes de línea y posiciones relativas coincidentes).

---

## 3. Celdas candidatas con camas — Medidas dimensionales

### 3.1 BED-F4-A — CAMA1.5 zona sur, F4 (posición 177.80, 20.58)

| ID medida | Handle(s) | Inicio (X, Y) | Fin (X, Y) | DIST (u) | Método | Confianza |
|-----------|-----------|---------------|------------|----------|--------|-----------|
| BED-F4-A_02 | 2D47 | 176.4527, 19.1769 | 180.3527, 19.1769 | **3.90 u** | Directo – capa DW | MEDIA |
| BED-F4-A_03 | 2CD7 | 175.6027, 19.4769 | 180.3527, 19.4769 | **4.75 u** | Directo – capa DW | MEDIA |
| BED-F4-A_04 | 2D43 | 177.8027, 18.9841 | 177.8027, 22.8269 | **3.84 u** | Directo – muro WALL | ALTA |
| BED-F4-A_05 | 2D50 | 177.6527, 18.9954 | 177.6527, 22.8269 | **3.83 u** | Directo – muro WALL | ALTA |

**Dimensión libre estimada zona sur:** ancho ~3.90–4.75 u × profundidad ~3.84 u  
**Limitación:** El ancho exacto libre (entre caras interiores de muro) no puede determinarse sin el plano acotado del arquitecto; las líneas DW pueden incluir el espesor de muro.

---

### 3.2 BED-F4-B — CAMA1B zona SE, F4 (posición 183.45, 20.24)

| ID medida | Handle(s) | Inicio (X, Y) | Fin (X, Y) | DIST (u) | Método | Confianza |
|-----------|-----------|---------------|------------|----------|--------|-----------|
| BED-F4-B_01 | 2D4C | 183.3027, 18.8563 | 183.3027, 20.9769 | **2.12 u** | Directo – muro WALL | ALTA |
| BED-F4-B_02 | 2D4A | 181.9527, 18.7767 | 181.9527, 21.6769 | **2.90 u** | Directo – muro WALL | ALTA |
| BED-F4-B_03 |
