# AUDITORÍA DE VARIABLES Y UNIDADES
## ACC José Peñalba.dwg — Proyecto HVAC Académico
**Fecha de auditoría:** 2026-12-06
**Modo:** Solo lectura — sin modificaciones al dibujo
**Elaborado con:** AutoCAD Assistant (modo auditoría)

---

## 1. Nombre del Dibujo Activo y Ruta

| Campo | Valor |
|---|---|
| Nombre del archivo | ACC José Peñalba.dwg |
| Ruta completa | C:\Users\josep\Downloads\ELECTROMECÁNICA\SEMESTRE 2 2026\air conditioning and refrigeration\ACR_JOSE_PENALBA_2026\00_ORIGINALES_NO_MODIFICAR\ACC José Peñalba.dwg |
| Carpeta | 00_ORIGINALES_NO_MODIFICAR |

> ⚠️ ADVERTENCIA: El archivo está en la carpeta 00_ORIGINALES_NO_MODIFICAR.
> Confirmar que se trabaja sobre una copia antes de cualquier edición futura.

---

## 2. Variables de Sistema — Valores Reportados por AutoCAD

| Variable | Valor declarado | Código AutoCAD | Observación |
|---|---|---|---|
| MEASUREMENT | imperial | 0 | ⚠️ INCORRECTO — ver verificación abajo |
| LUNITS | Decimal | 2 | Unidades de longitud en formato decimal |
| INSUNITS | Inches | 1 | ⚠️ INCORRECTO — ver verificación abajo |
| AUNITS | Decimal degrees | 0 | Ángulos en grados decimales |
| ANGBASE | 0° | — | Base angular en eje X positivo |
| ANGDIR | counterclockwise | — | Dirección antihoraria |
| DIMLUNIT | Decimal | 2 | Unidades de cotas en decimal |
| Precisión de longitud | 4 decimales | — | |
| Precisión de cotas | 4 decimales | — | |
| Estilo de texto activo | Standard | — | |
| Estilo de cotas activo | Standard | — | |
| Capa activa | 0 | — | |
| Layout activo | (Model Space) | — | |

### Límites del dibujo (LIMITS)

| Punto | X | Y |
|---|---|---|
| Mínimo | 0.0000 | 0.0000 |
| Máximo | 12.0000 | 9.0000 |

> Nota: Los límites 12 × 9 unidades son inconsistentes con una escala en pulgadas
> (resultaría en 30 × 23 cm). Esto anticipaba el error de INSUNITS confirmado abajo.

---

## 3. Verificación de Escala Real — Evidencia Doble

| # | Elemento medido | Bloque / Capa | Valor DIST | Valor real conocido | Resultado |
|---|---|---|---|---|---|
| 1 | Hoja de puerta | PUERTA 0.80 / DOOR WINDOW 1 100 | 0.8000 ud | 0.80 m | ✅ Confirmado |
| 2 | Espesor de muro junto a puerta | WALL 1 100 | 0.1500 ud | 0.15 m (muro divisorio típico) | ✅ Confirmado |

### Conclusión verificada

> **1 unidad de dibujo = 1 metro real. Escala 1:1.**
>
> INSUNITS declara "Inches" y MEASUREMENT declara "Imperial".
> Ambos valores son INCORRECTOS. La geometría del DWG está en METROS.
> No usar INSUNITS como referencia de unidades reales en este archivo.
> Unidad real verificada mediante dos mediciones independientes con DIST.

---

## 4. Estructura del Dibujo

| Parámetro | Valor |
|---|---|
| Total de capas | 23 |
| Total de entidades | 9,124 |
| Total de definiciones de bloques | 34 |
| Total de referencias de bloques insertadas | 276 |
| XREFs vinculadas | 0 (ninguna) |
| Imágenes raster vinculadas | 0 (ninguna) |
| PDF underlays | 0 (ninguna) |
| DGN underlays | 0 (ninguna) |
| DWF underlays | 0 (ninguna) |

---

## 5. Layouts

| Nombre | Orden | Formato / Tamaño | Configuración de trazado | Rotación |
|---|---|---|---|---|
| Model | 0 | ANSI A (8.50 × 11.00 in) | None | 90° |
| Projects1200x1100 | 1 | Raster 1200 × 1100 px | PublishToWeb PNG.pc3 | 0° |

> Solo existe un layout de papel, configurado para exportar a PNG.
> No hay layouts de impresión en papel estándar (A1, A2, etc.).
> Las escalas de viewport requieren inspección manual dentro del layout.

---

## 6. Organización del Model Space

El dibujo contiene 10 vistas organizadas en Model Space en dos filas:

### Fila superior — Elevaciones y secciones

| Rótulo | Handle | Posición X | Posición Y |
|---|---|---|---|
| Section A-A | 81BB | 23.57 | 54.85 |
| Section B-B | 81BC | 81.31 | 55.22 |
| Front Elevation | 81BD | 140.37 | 56.17 |
| West Elevation | 81BE | 205.27 | 56.07 |

### Fila inferior — Plantas de piso

| Rótulo | Handle | Posición X | Posición Y |
|---|---|---|---|
| Basement Floor Plan | 81BF | 25.40 | 15.62 |
| Ground Floor Plan | 81C0 | 71.81 | 13.11 |
| First Floor Plan | 81C1 | 123.91 | 14.85 |
| **Second Floor Plan** | **81C2** | **174.32** | **14.82** |
| Third Floor Plan | 81C3 | 216.73 | 14.91 |
| Roof Floor Plan | 81C4 | 265.78 | 14.88 |

> El Second Floor Plan se ubica en la franja X: ~155–210, Y: ~15–45
> del espacio de modelo. Es el cuarto plano de izquierda a derecha
> en la fila de plantas.

---

## 7. Polilíneas Cerradas — Resultado de Auditoría

| Handle | Capa | Área (m²) | Perímetro (m) | Vértices | Contenido verificado |
|---|---|---|---|---|---|
| 36C7 | SEGMENTED 1 100 | 20.00 | 18.00 | 4 | Zona estacionamiento (3 autos) — Basement |
| 36C8 | SEGMENTED 1 100 | 5.76 | 9.60 | 4 | Zona estacionamiento (2 autos) — Basement |
| 36C9 | SEGMENTED 1 100 | 31.04 | 24.80 | 6 | Zona estacionamiento (5 autos) — Basement |

> ⚠️ CONCLUSIÓN: No existen polilíneas cerradas que delimiten recintos habitables.
> Las 3 únicas polilíneas cerradas de la capa SEGMENTED 1 100 corresponden
> a zonas de estacionamiento en el Basement Floor Plan.
> Los muros están representados como líneas/polilíneas abiertas en WALL 1 100.
> Las áreas de espacios HVAC NO son calculables automáticamente desde este DWG.

---

## 8. Dimensiones Verificadas con DIST

| # | Elemento | Capa | Valor DIST (m) | Ángulo XY | Delta X | Delta Y | Evidencia |
|---|---|---|---|---|---|---|---|
| 1 | Hoja puerta PUERTA 0.80 | DOOR WINDOW 1 100 | 0.8000 | 180° | -0.8000 | 0.0000 | Verificación de escala |
| 2 | Espesor muro junto a puerta | WALL 1 100 | 0.1500 | 270° | 0.0000 | -0.1500 | Verificación de escala |

> Dimensiones adicionales de muros y recintos: PENDIENTE DE MEDICIÓN MANUAL.
> Procedimiento: usar DIST entre extremos de muros en WALL 1 100.
> Valores esperados: muros exteriores 0.20–0.25 m, divisorios 0.10–0.15 m.

---

## 9. Procedimiento para Comparar con PDF SECOND_FLOOR_PLAN_REV02.pdf

1. Abrir el PDF en visor (Adobe Acrobat o navegador).
2. Identificar una dimensión acotada conocida en el PDF (ancho de pasillo,
   longitud de fachada, etc.).
3. Ejecutar DIST en AutoCAD entre los mismos dos puntos.
4. Calcular factor de escala: Factor = Valor_PDF / Valor_DWG.
5. Si Factor ≈ 1.0 → el PDF fue generado directamente del DWG a escala 1:1.
6. Verificar con mínimo 3 dimensiones independientes.
7. Comparar bloques: verificar que puertas, sanitarios y mobiliario del DWG
   coincidan en posición y tipo con el PDF.
8. Comparar capas: WALL 1 100, DOOR WINDOW 1 100, FURNITURE F 1 100
   deben corresponder a los elementos del plano PDF.
9. Documentar cualquier discrepancia en tabla de observaciones.

---

## 10. Datos No Verificables / Pendientes

| # | Dato | Razón |
|---|---|---|
| 1 | Escala de viewport en layout PNG | Requiere inspección manual dentro del layout |
| 2 | Áreas de recintos habitables | No existen polilíneas cerradas de recintos |
| 3 | Dimensiones de muros y vanos del Second Floor | Pendiente de medición manual con DIST |
| 4 | Handles individuales de entidades de muro | Requiere LIST manual por entidad |
| 5 | Atributos de bloques (tags/valores) | Requiere DATAEXTRACTION o LIST por bloque |
| 6 | Comparación con PDF REV02 | Requiere proceso manual descrito en punto 9 |
| 7 | Bloques HVAC (ductos, difusores, equipos) | No detectados — capas HVAC vacías |
| 8 | Nombre real de cada recinto del Second Floor | No hay texto de rótulos de habitación detectado |

================================================================================
RESUMEN EJECUTIVO DE AUDITORÍA
ACC José Peñalba.dwg — Proyecto HVAC Académico
Fecha: 2026-12-06 | Modo: Solo lectura
================================================================================

ARCHIVO
  Nombre : ACC José Peñalba.dwg
  Ruta   : C:\Users\josep\Downloads\ELECTROMECÁNICA\SEMESTRE 2 2026\
            air conditioning and refrigeration\ACR_JOSE_PENALBA_2026\
            00_ORIGINALES_NO_MODIFICAR\ACC José Peñalba.dwg
  ALERTA : Archivo ubicado en 00_ORIGINALES_NO_MODIFICAR — verificar que
            se trabaja sobre copia.

UNIDADES
  Sistema declarado : Imperial / INSUNITS = Inches  ← INCORRECTO
  Unidad real       : METRO (m) — verificado con DIST
  Escala            : 1:1 (1 unidad de dibujo = 1 metro real)
  Evidencia 1       : DIST sobre PUERTA 0.80 = 0.8000 ud = 0.80 m ✓
  Evidencia 2       : DIST sobre muro WALL 1 100 = 0.1500 ud = 0.15 m ✓

ESTRUCTURA DEL DIBUJO
  Capas             : 23 total
  Capas con datos   : 17
  Capas HVAC vacías : gas, agua caliente, agua fría, SCI, Layer1 (5 capas)
  Entidades totales : 9,124
  Bloques definidos : 34 tipos
  Bloques insertados: 276 referencias
  XREFs             : 0 (ninguna)
  Imágenes/PDF/DGN  : 0 (ninguno)
  Layouts           : 2 (Model + Projects1200x1100 PNG)

VISTAS EN MODEL SPACE
  4 elevaciones/secciones (fila superior, Y ~ 55–75)
  6 plantas de piso (fila inferior, Y ~ 13–45):
    Basement | Ground | First | SECOND | Third | Roof

SECOND FLOOR PLAN
  Rótulo handle     : 81C2
  Posición rótulo   : X=174.32, Y=14.82
  Franja del plano  : X ~ 155–210, Y ~ 15–45
  Tipología         : Piso de habitaciones (hotel/residencia)
  Bloques detectados: ~60 referencias en la zona
    - Camas (CAMA, CAMA1B, CAMA1.5)    : 7 unidades
    - Inodoros (INO-1)                  : ~12 unidades
    - Lavamanos (LAV-2)                 : ~12 unidades
    - Puertas 0.90 m                    : ~8 unidades
    - Puertas 0.70 m                    : ~10 unidades
    - Puertas 0.80 m                    : 3 unidades
    - Puertas 0.60 m (P0.601)           : 2 unidades
    - Arbustos (ARBUS)                  : 4 unidades (fachada)
    - Bloque dinámico A$C1E3A252D       : 4 unidades (posible escalera)
    - Silla                             : 1 unidad
    - Urinario                          : 1 unidad

POLILÍNEAS CERRADAS
  Total encontradas : 275
  Por capa          :
    FURNITURE F 1 100  : 197 (contornos de mobiliario, área 0.0003–36.16 m²)
    DOOR WINDOW 1 100  : 51  (contornos de puertas/ventanas)
    CUT 1 100          : 24  (cortes, área fija 0.0361 m² c/u)
    SEGMENTED 1 100    : 3   (zonas de estacionamiento — Basement)
  Recintos habitables: NINGUNO — no existen polilíneas cerradas de recintos
  Áreas HVAC         : NO calculables automáticamente desde este DWG

DIMENSIONES VERIFICADAS
  PUERTA 0.80        : 0.80 m (confirmado)
  Muro divisorio     : 0.15 m (confirmado)
  Resto de muros     : PENDIENTE de medición manual con DIST

CAPAS HVAC
  gas                : Existe, VACÍA
  agua caliente      : Existe, VACÍA
  agua fría          : Existe, VACÍA
  SCI                : Existe, VACÍA (posible sistema contra incendio)
  Layer1             : Existe, VACÍA
  CONCLUSIÓN         : El DWG es una base arquitectónica. El trabajo HVAC
                       no ha sido dibujado aún sobre este archivo.

DATAEXTRACTION
  Estado             : Pendiente de ejecución manual
  Comando            : DATAEXTRACTION
  Archivo destino    : SECOND_FLOOR_ENTITY_INVENTORY_REV00.csv
  Campos sugeridos   : Name, Layer, Position X, Position Y, Handle

COMPARACIÓN CON PDF REV02
  Estado             : Pendiente de ejecución manual
  Procedimiento      : Ver Sección 9 de este documento

================================================================================
FIN DEL RESUMEN
================================================================================
