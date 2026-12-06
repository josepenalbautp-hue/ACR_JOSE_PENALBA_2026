# INDEPENDENT HVAC METHOD REVIEW — REV00

**Status:** Initial method-review summary; no project load, CFM, duct size, diffuser or AHU has been calculated or accepted.

## Executive summary

The document establishes a non-deferential verification framework that will govern all subsequent numerical work. Its principal contents are:

* **Component Checklists:** Covering conduction, glass/solar, people, lighting, equipment, infiltration, and ventilation. Each checklist item specifies the required primary data, units, and pass criteria.
* **Indispensable Data List:** Includes mandatory inputs and the IP units that must be maintained throughout the calculation chain.
* **Methodological Statements:** Details the correct application of the sensible airflow formula:
  $$\mathrm{CFM} = \frac{Q_s}{1.08 \times \Delta T}$$
  and the reasons why substitution of total load ($Q_t$) for sensible load ($Q_s$) is erroneous. The proportional-area allocation formula is likewise shown to be inadequate as a substitute for room-by-room calculation.
* **Independent Verification Protocol:** To be applied to every numerical result received from Claude, Copilot, Gemini, or any other source. The protocol requires:
  * Entry data
  * Formula
  * Substitution
  * Independent result
  * Tolerance
  * Source citation
  * Engineering consequence for every discrepancy
* **Explicit Prohibitions:** 
  * No invention of missing table values.
  * No equipment selection prior to confirmed load, CFM, and ESP.
  * No mixing of unit systems in intermediate steps.

---

### Next Steps & Deliverable Gate

The next deliverable (`INDEPENDENT_HVAC_CALCULATION_QA_REV01.md`) will be generated only after numerical results are submitted for independent recalculation from primary data. Until that time, no load, airflow, or equipment capacity is accepted.