# AUDITORÍA DE UNIDADES Y BASE REGLAMENTARIA — ACR GROUND FLOOR

**Fecha:** 2026-12-06  
**Revisión:** REV00  
**Alcance:** revisión documental y reglamentaria preliminar, no sustituye interpretación formal de la JTIA.

## 1. RAV de Panamá — fuente y parámetros identificados

La Resolución JTIA No. 117 de 11 de diciembre de 2013 aprobó el Reglamento de Aire Acondicionado y Ventilación (RAV). Fue publicada en la Gaceta Oficial No. 27472-A el 11 de febrero de 2014. El documento indica que su cumplimiento es obligatorio a nivel nacional y que la JTIA es la entidad facultada para interpretaciones formales.

Fuentes:
- Procuraduría de la Administración, ficha legal de Resolución 117: https://infojuridica.procuraduria-admon.gob.pa/norma_screen?numsec=47770
- JTIA, buscador legal de reglamentos: https://admin.jtiapanama.org.pa/formularios/buscador_legal_iframe.php?c=MV8zPw%3D%3D
- Copia de Gaceta Oficial 27472-A / RAV: https://capac.org/wp-content/uploads/2022/12/5-Reglamento-de-Aire-Acondicionado-y-Ventilacion-Resolucio%CC%81n-117-2013.pdf
- Gaceta Oficial No. 30222, Resolución JTIA 010 de 10 de febrero de 2025 (comité consultivo RAV): https://www.gacetaoficial.gob.pa/storage/gacetas/2025/02/30222/110600.pdf

El sitio de la JTIA consultado incluye el RAV dentro de sus Reglamentos de Seguridad. La Gaceta de 2025 confirma la designación de un comité para análisis, estudio y aplicación del RAV. La ficha legal de Procuraduría no registra vigencias adicionales en su apartado de “Vigencias de la norma”. Esto no prueba por sí mismo que no existan modificaciones posteriores; antes de una declaración de vigencia plena debe revisarse el buscador y las Gacetas posteriores.

## 2. Condiciones interiores

RAV, Sección 3.2.2:
- Temperatura interior de bulbo seco de diseño: 24 °C = 75.2 °F.
- Humedad relativa de diseño: 50–60 %.
- Excepciones para ambientes especiales (por ejemplo, hospitales, laboratorios, procesos y almacenes sensibles).

Para la memoria académica se puede expresar el cálculo en unidades IP, pero se debe conservar la referencia reglamentaria en SI y dejar visible la conversión.

## 3. Condiciones exteriores

RAV, Sección 3.2.1 y Tabla 3.1:
- La tabla se basa en estaciones de ETESA seleccionadas en el país.
- Para Los Santos: 36.2 °C y 82 % HR (equivalentes aproximados: 97.16 °F y 82 % HR).
- Para Divisa: 37.5 °C y 84 % HR (equivalentes: 99.50 °F y 84 % HR).
- La elección debe basarse en la ubicación real del edificio. No se adopta Los Santos ni Divisa solo porque el curso se imparte en UTP Azuero.
- La tabla presenta temperatura máxima y humedad relativa máxima de la localidad. No se debe afirmar que ambos extremos ocurren simultáneamente si no se dispone de esa evidencia.

RAV, Sección 3.2.3 exige incorporar datos climatológicos horarios puntuales de temperatura, radiación solar, viento y humedad para días típicos del año procedentes de registros anuales de ETESA. También exige considerar orientación, dimensiones, color y transferencia de calor de superficies exteriores, además de alumbrado, equipos, ocupantes, ventilación y extracción.

**Implicación:** abril a las 15:00 es una condición temporal a comprobar con el registro horario de ETESA de la estación representativa; no es por sí sola un dato de diseño suficiente.

## 4. Aire exterior / ventilación

RAV, Tabla 4.3.3, fija caudales mínimos según clasificación de ocupación, personas y área. Ejemplos:
- Recámaras de hotel: 2.5 L/s·persona y 0.3 L/s·m².
- Áreas de juego/casinos: 3.8 L/s·persona y 0.9 L/s·m².
- Pasillos de educación: 0.3 L/s·m² (la aplicabilidad depende del uso real del espacio).
- Espacios de oficina: 2.5 L/s·persona y 0.3 L/s·m².

No seleccionar una fila hasta confirmar el uso real del recinto. La ventilación exterior mínima no debe confundirse con el caudal total de suministro recirculado. El RAV especifica que el aire exterior mínimo requerido no se recircula.

Si un mismo sistema sirve espacios con distintos requerimientos de ventilación, revisar la corrección de aire exterior del RAV, Sección 4.3.6; no sumar porcentajes o caudales sin aplicar el método correspondiente.

## 5. Requisitos físicos para coordinación CAD

RAV, Sección 1.2.1:
- El cuarto de máquinas debe tener área mínima del 5 % del área acondicionada por el sistema.
- Esa condición no aplica cuando los tamaños de equipos/accesorios se muestran a escala e incluyen distancias de separación y mantenimiento exigidas por fabricantes.

RAV, Sección 1.2.3:
- Se requiere un espacio libre mínimo de 30 cm entre el nivel inferior de losas/vigas y el nivel superior del cielo raso para ductos sobre cielo raso, salvo ductos expuestos.

No basta con colocar un símbolo “UMA” en una habitación pequeña: mostrar a escala dimensiones y claros de servicio, o comprobar el criterio de área indicado.

## 6. Unidades en AutoCAD — corrección de interpretación

La información que el estudiante compartió menciona:
- Archivo del registro: `DSTF_JOSE_PENALBA_ACS_REV03_WORKING.dwg`.
- `INSUNITS = 1`.
- `MEASUREMENT = 0`.
- `LUNITS = 2`.

Esta información **no está identificada como perteneciente al dibujo ACR** `ACC José Peñalba.dwg`. No debe copiarse como diagnóstico del DWG ACR sin verificar variables en ese archivo.

Según Autodesk:
- `INSUNITS=1` significa **inches (pulgadas)**, no pies. `INSUNITS=2` significa feet (pies). Esta variable define las unidades usadas para escala automática al insertar bloques, imágenes o XREFs; no convierte las entidades existentes.
- `MEASUREMENT=0` selecciona patrones de sombreado y tipos de línea imperiales; `1` selecciona los métricos. No demuestra por sí solo la unidad geométrica de las entidades.
- `LUNITS=2` es formato lineal Decimal. No significa “pies” ni establece escala real. El formato de cotas tiene variables de estilo separadas como `DIMLUNIT`.

Referencias Autodesk AutoCAD:
- INSUNITS: https://help.autodesk.com/cloudhelp/2026/ESP/AutoCAD-LT/files/GUID-A58A87BB-482B-4042-A00A-EEF55A2B4FD8.htm
- MEASUREMENT: https://help.autodesk.com/cloudhelp/2021/ESP/AutoCAD-Core/files/GUID-1D074C55-0B63-482E-8A37-A52AC0C7C8FE.htm
- LUNITS: https://help.autodesk.com/cloudhelp/2025/ENG/AutoCAD-Core/files/GUID-D7C80D1F-B1C0-44A9-898E-B3100FF391CB.htm

### Método de verificación para ACR DWG

1. Abrir una copia del archivo `ACC José Peñalba.dwg`; preservar intacto el original.
2. Consultar `INSUNITS`, `MEASUREMENT`, `LUNITS`, `DIMLUNIT`, estilo de cota, `UNITS`.
3. Medir un vano o muro con dimensión arquitectónica nominal conocida mediante `DIST` y `LIST`.
4. Comparar la longitud medida con la dimensión nominal esperada en in/ft/m.
5. Repetir en dos o tres elementos independientes; no validar unidades usando una sola distancia de 18.0000 sin identificar sus extremos.
6. Solo después decidir si la geometría está dibujada en ft, in o m y definir cómo convertir una copia a unidades IP. No cambiar solo `INSUNITS` suponiendo que reescala el dibujo.

## 7. Ductulator virtual

El ductulator de Ocean HVAC admite selección por fricción o velocidad, tasa de fricción en in.w.g. por 100 ft, longitud total equivalente y CFM o tamaño de ducto. La herramienta es una calculadora preliminar; no sustituye el cálculo de pérdidas de los accesorios reales, la comprobación de ESP del ventilador, el balance de ramales ni la selección acústica.

URL: https://www.oceanhvac.com/ductulator/

## 8. Observaciones y acciones

| Código | Prioridad | Hallazgo | Acción para cierre | Estado |
|---|---|---|---|---|
| REG-001 | ALTA | Ubicación exacta del edificio no se ha identificado. | Confirmar municipio/estación ETESA antes de elegir fila de Tabla 3.1. | ABIERTO |
| REG-002 | ALTA | La condición abril-15:00 aún no tiene una fuente horaria vinculada a ETESA. | Obtener datos por hora coincidentes de T, radiación, viento y HR. | ABIERTO |
| REG-003 | ALTA | No se ha identificado el uso de todos los espacios de Ground Floor. | Inventario por recinto y selección de fila Tabla 4.3.3. | ABIERTO |
| CAD-001 | ALTA | Variables INSUNITS/MEASUREMENT/LUNITS aportadas pertenecen en el registro a un dibujo DSTF. | Verificar variables del DWG ACR concreto y cotejar dimensiones. | ABIERTO |
| CAD-002 | MEDIA | “Inglés” es ambiguo: pulgadas vs. pies. | Adoptar unidad geométrica única (probablemente ft) y cotas/etiquetas coherentes. | ABIERTO |
| CAD-003 | MEDIA | RAV está expresado en SI, mientras la entrega académica se pide en IP. | Mantener valores de referencia RAV en SI y reportar equivalentes IP con conversión. | ABIERTO |
| CAD-004 | MEDIA | Cuarto de máquinas, ductos y cielo raso requieren coordinación física. | Mostrar dimensiones y claros reales a escala. | ABIERTO |
