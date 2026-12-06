# 03 — Duct Design and Airflow

## Método
Dimensionamiento inicial por igual fricción usando el caudal de cada tramo y una tasa de fricción seleccionada de acuerdo con el material de clase y la capacidad de presión estática del ventilador.

## Datos por recinto
- carga sensible (Qs);
- temperatura de recinto y temperatura de suministro;
- CFM terminal;
- cantidad y caudal de difusores;
- aire exterior y retorno, si aplica.

Para aire estándar IP: `CFM = Qs / (1.08 × ΔT)`. Esta relación usa carga sensible, no carga total. El factor 1.08 es aproximado y requiere corrección por densidad cuando el aire no está en condiciones estándar.

## Datos por tramo
ID, origen/destino, CFM acumulado, longitud real, longitud equivalente de accesorios, sección rectangular o diámetro equivalente, velocidad, fricción y pérdida de presión.

## Verificaciones
- balance de suma de terminales = caudal total de la UMA;
- velocidad en troncal, ramal y cuello de difusor;
- pérdidas de fricción y accesorios;
- ESP requerido frente a ESP disponible;
- compuertas de balance y acceso de mantenimiento;
- coordinación con vigas, luminarias, plafones y arquitectura.

El método de repartir CFM por proporción de áreas solo puede usarse como estimación preliminar si se demuestra que las cargas por unidad de área son semejantes. No se utilizará como resultado definitivo sin esa comprobación.