# CLIMATE_AND_REGULATORY_DESIGN_BASIS_SECOND_FLOOR_REV01

**Document Status:** Revision 01 (Supersedes REV00 and integrates confirmed site locality: Hotel, Second Floor, La Villa de Los Santos, District of Los Santos, Province of Los Santos, Republic of Panama)

**Date:** 2026-12-06

**Scope:** Defensible meteorological, psychrometric, and Panamanian regulatory (RAV) design inputs for Second Floor HVAC load calculations. Room-by-room load calculations and equipment selection are intentionally excluded from this deliverable.

## 1. Executive Conclusion

1. **Primary Candidate Meteorological Station:** With the project locality confirmed in **La Villa de Los Santos** (District of Los Santos, Province of Los Santos, Azuero Peninsula), **ETESA Station 128-001 (Los Santos)** (`07°56'27" N, 80°25'03" W`, elevation **16 m a.s.l.**) is geographically co-located within the La Villa de Los Santos area near the Río La Villa outlet and is the primary candidate baseline station. Stations in Las Tablas, Guararé, Pocrí, Valle Rico, or Chitré are **not** automatically representative due to coastal/inland exposure differences and microclimatic gradients, though **130-002** (Parita/Chitré basin, 43 m a.s.l.) and **126-010** (Valle Rico, 173 m a.s.l.) serve only as regional reference comparators.

2. **Data-Access Blocker for Coincident Design Conditions:** Publicly accessible hydrological and environmental reports confirm Station `128-001` coordinates, elevation, and historical operation (Type A / agro-climatic record beginning 1964–1965 through at least 2017–2020), including monthly temperature and relative humidity records. However, **raw hourly observations (15:00 April series) and ASHRAE-style coincident design percentiles (0.4%, 1.0%, 2.0% DB/MCWB) are not publicly published in open-access ETESA tables** and cannot be fabricated.

3. **Evaluation of the "April / 15:00" Condition:** The proposed **April / 15:00** condition is classified strictly as a **preliminary design-analysis scenario**, not a verified outdoor design condition. In the Pacific Azuero dry-to-wet transition (late dry season in April), 15:00 captures high afternoon sensible solar/thermal load, but April coincides with rising atmospheric moisture prior to peak May–October rainfall—meaning latent enthalpy peaks or alternative afternoon hours (e.g., 13:00–16:00 in March–May) remain unverified until ETESA hourly records are obtained.

4. **Panamanian Regulatory Status (RAV):** The **Reglamento de Aire Acondicionado y Ventilación para la República de Panamá (RAV)**, approved via **JTIA Resolution N.º 117 of December 11, 2013** and published in **Gaceta Oficial N.º 27472-A (February 11, 2014)**, remains the **active technical regulation** listed by JTIA. Subsequent resolutions—such as JTIA Resolution N.º 005 (2021) and the designation published in **Gaceta Oficial N.º 30155 (November 7, 2024)**—concern the appointment of members to the *Comité Consultivo Permanente (CCP)* and do **not** amend or repeal the 2013 technical standard.

5. **Exact PDF Page-Number Blocker:** Because the local file `RAV-Panama-2013.pdf` could not be parsed page-by-page in this session, exact internal PDF page numbers for every article/table are explicitly flagged as `[PENDING LOCAL PDF PAGE VERIFICATION]` alongside verified section/table identifiers from the official text.

## 2. Candidate ETESA Station Comparison Table

*Reference Site Coordinates (La Villa de Los Santos urban center, approximate):* `07°56' N, 80°25' W`, \~15–20 m a.s.l. (coastal plain / lower Río La Villa valley). Straight-line distances below are geometric estimates based on published station coordinates and are flagged where exact site parcel coordinates remain pending.

| Official Station Name & ETESA Code | Coordinates & Elevation | Approx. Straight-Line Distance from La Villa de Los Santos | Available Meteorological Variables (Verified in Official Reports) | Data Period, Completeness & Source | Representativeness Assessment for La Villa de Los Santos Hotel | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| **LOS SANTOS** (`128-001`) | `07°56'27" N`, `80°25'03" W` (also listed rounded as `07°57' N, 80°25' W`); **16 m a.s.l.** | **\~0.5 – 2.0 km** (located inside the corregimiento/urban perimeter of La Villa de Los Santos near Río La Villa outlet) | Classified as Type **A** (climatological/agrometeorological): precipitation, air temperature, relative humidity (min/max/mean monthly documented in MiAmbiente baseline), evaporation. | Installed **1964-10-01** / records **1965–2017** in ACP/MiAmbiente syntheses; active in ETESA 2020 transparency logs. Hourly series completeness: *unverified (not public)*. | **PRIMARY CANDIDATE (Accepted as baseline candidate).** Virtually identical elevation (\~16 m), distance from coast (\~4–5 km from Gulf of Parita), and valley exposure. Requires formal ETESA data request for hourly DB/RH/solar records. | 
| **GUARARÉ** (`126-001` / INEC map ref. 10) | `07°49' N`, `80°17' W` (approx.); low coastal plain | **\~18 – 20 km** SE | Primarily pluviometric / basic surface observations in INEC/ETESA catalogs. | Historical INEC/ETESA network listing; full variable set and active hourly DB/WB availability *unverified*. | **REJECTED as primary.** Further southeast along the Gulf of Panama coast with different sea-breeze orientation and no verified superiority over co-located `128-001`. | 
| **LAS TABLAS** (Basin `126` local station; distinct from `128-001`) | `~07°46' N`, `80°16' W` (District of Las Tablas, Basin 126) | **\~24 – 26 km** SE | Pluviometric / regional meteorological references in MiAmbiente Basin 126 studies. | Referenced in regional vulnerability/basin documents; hourly psychrometric records *not verified*. | **REJECTED.** Located in a different hydrographic basin (Cuenca 126) \~25 km away; must not be substituted for La Villa de Los Santos. | 
| **POCRÍ** (`126-002`) | `07°39'43" N`, `80°07'08" W`; **70 m a.s.l.** | **\~45 km** SE | Precipitation and regional hydro-climatic parameters. | **1970–2017** (ACP Parita/La Villa hydrology reports). | **REJECTED.** Excessive distance (\~45 km), higher elevation (70 m vs. 16 m), and southern coastal exposure. | 
| **VALLE RICO** (`126-010`) | `07°37'23" N`, `80°21'11" W`; **173 m a.s.l.** | **\~36 km** S | Precipitation and temperature/climate station in Basin 126. | **1972–2017** (ACP hydrology reports). | **REJECTED.** Interior upland elevation (173 m a.s.l.) introduces adiabatic cooling (\~1.0–1.5 °C lower temperature) and inland convective behavior unrepresentative of La Villa (16 m). | 
| **MACARACAS** (`128-004`) | Upper/middle Cuenca 128 (interior Los Santos) | **\~35 – 40 km** SW | Precipitation / hydrological monitoring. | Active in ETESA 2020 logs; full hourly psychrometric series *unverified*. | **REJECTED.** Inland upper-basin foothill microclimate, not representative of the coastal plain at La Villa de Los Santos. | 
| **CHITRÉ / PARITA BASIN** (`130-002` / `130-xxx`, Herrera Province) | `~07°57' N`, `80°26'–80°38' W`; **43–60 m a.s.l.** | **\~5 – 22 km** NW (across Río La Villa in Herrera Province) | Regional meteorological / precipitation / temperature stations in Basin 130. | Multi-decadal records in INEC/MiAmbiente (e.g., from 1972). | **SECONDARY COMPARATOR ONLY.** Separated only by Río La Villa (\~5 km to Chitré), but `128-001` sits directly in La Villa de Los Santos; `130-002` should only be used for cross-checking gaps if ETESA confirms data continuity. | 

## 3. April / 15:00 Climate Comparison & Critical Evaluation

### 3.1 Epistemological Classification of Available Data

To prevent mixing unverified numbers with measured records, all climate parameters for La Villa de Los Santos (`128-001`) are strictly separated below:

| Parameter | Measured Hourly ETESA Record (April 15:00) | Published Climatological Summaries (`128-001`) | Engineering / Standard Reference Assumption | Verification Status | 
| ----- | ----- | ----- | ----- | ----- | 
| **Dry-Bulb Temperature (**$DB$**) at 15:00 April** | **Not publicly available** (requires ETESA raw hourly dataset purchase/request). | Monthly mean/max/min air temperature series exist in ETESA archives and MiAmbiente basin diagnostics, but specific April 15:00 tabular values are not extracted in open PDFs. | **Unverified hypothesis (`April / 15:00`)** — cannot be assigned a definitive °C/°F value without raw station records. | **PENDING ETESA DATA** | 
| **Coincident Wet-Bulb (**$WB$**) or Relative Humidity (**$RH$**) at 15:00 April** | **Not publicly available** as coincident hourly pairs. | MiAmbiente Río Parita/La Villa baseline cites ETESA `128-001` monthly minimum, maximum, and mean relative humidity graphs, confirming the sensor exists at `128-001`, but hourly 15:00 coincident values are not tabulated. | Afternoon $RH$ in coastal Azuero during April typically drops from nocturnal saturation toward afternoon minimums while dew point begins rising ahead of May rains (**qualitative climatological behavior only**). | **PENDING ETESA DATA** | 
| **Global Solar Radiation (**$G_h$**)** | **Not verified** in public summaries for `128-001`. | Standard clear-sky solar geometry for latitude `7.94° N` in April (solar declination $\approx +8^\circ$ to $+14^\circ$, near-zenith midday sun) produces high afternoon solar gain on West/Southwest facades at 15:00. | Must be calculated via ASHRAE clear-sky solar irradiance model for `7°56'27" N` unless ETESA provides pyranometer series for `128-001`. | **MODEL / CLEAR-SKY CALCULATION** | 
| **Barometric Pressure (**$P_b$**)** | **Not verified** as hourly barometer series for `128-001`. | Station elevation is verified at **16 m a.s.l.**. | By standard atmosphere relation at $z = 16\text{ m}$ ($52.5\text{ ft}$): $P_b \approx 101.13\text{ kPa}$ ($29.86\text{ inHg}$), within **0.2%** of standard sea-level psychrometric chart pressure ($101.325\text{ kPa}$ / $29.921\text{ inHg}$). | **STANDARD ALTITUDE DERIVED** | 

### 3.2 Engineering Evaluation of the "April / 15:00" Design-Analysis Condition

* **Why April / 15:00 is plausible for Peak Sensible Envelope Load:** In the Azuero dry arc (*Arco Seco*), March and April represent the culmination of the dry season with high insolation, low afternoon cloud cover relative to wet-season months, and elevated daytime dry-bulb temperatures. At **15:00 (3:00 p.m.)**, outdoor air temperature typically approaches its diurnal maximum while West-facing hotel guest room glazing and walls experience intense afternoon solar irradiance.

* **Critical Limitations as a Sole HVAC Design Condition:**

  1. **Latent Load & Outdoor Air Enthalpy Blind Spot:** In tropical coastal climates like La Villa de Los Santos, peak wet-bulb temperature ($WB$) and peak specific enthalpy ($h$) frequently occur in **May, June, or September–October** (or during mid-day high-dew-point sea breezes) rather than at 15:00 in April. Because hotel guest rooms require continuous mechanical outdoor ventilation (per RAV), underestimating outdoor air enthalpy will undersize the cooling coil's latent (dehumidification) capacity.

  2. **Orientation & Zone Diversity:** A single snapshot at 15:00 captures West-facing peak solar loads, whereas East-facing guest rooms peak in the morning (08:00–10:00) and South-facing facades peak near solar noon.

  3. **Lack of Statistical Exceedance Basis:** Without multi-year hourly data from ETESA Station `128-001` (e.g., 10–30 years of hourly $DB$ and $RH$), it is impossible to verify whether a specific April 15:00 value corresponds to a 0.4%, 1.0%, 2.0% design condition or an unrepresentative extreme/average.

## 4. Recommended Preliminary Outdoor Design Basis & Uncertainty

### 4.1 Preliminary Outdoor Design Recommendation

1. **No Defensible Numerical Outdoor** $DB / WB$ **Can Be Locked Yet:** Because verified hourly ETESA records for Station `128-001` are not yet in the project repository, **no specific outdoor** $DB$ **or coincident** $WB$ **pair is recommended as a final design basis in REV01**. Any numerical value inserted prior to obtaining ETESA `128-001` data would be an unverified assumption.

2. **Recommended Design Criterion Once ETESA `128-001` Data Are Acquired:**

   * **Data Period:** Request at least **10 to 20 years** of hourly dry-bulb temperature ($DB$) and relative humidity ($RH$) from ETESA Station `128-001` (e.g., 2005–2025 subset from its 1965–present archive).

   * **Cooling Design Percentile (ASHRAE Fundamentals / Hospitality Standard):** Extract the **1.0% annual cooling design condition** ($DB_{1.0\%}$ and Mean Coincident Wet-Bulb $MCWB_{1.0\%}$) for standard commercial hotel load sizing, and check the **1.0% dehumidification condition** ($DP_{1.0\%}$ / peak enthalpy) to verify outdoor ventilation air coil capacity.

   * **Barometric Pressure Basis:** Use $101.13\text{ kPa}$ **(**$29.86\text{ inHg}$**)** corresponding to **16 m a.s.l.**; standard sea-level psychrometric charts ($29.921\text{ inHg}$) introduce $<0.2\%$ error in humidity ratio and are acceptable for preliminary hand checks, provided final software calculations use exact site elevation.

3. **Interim Sensitivity Protocol (If Academic Calculations Must Proceed Immediately):** If the academic schedule requires running preliminary load sensitivity before ETESA delivers raw hourly series, any assumed $DB / RH$ pair (such as the April/15:00 scenario) must be explicitly labeled **"PROVISIONAL SENSITIVITY INPUT — UNVERIFIED BY ETESA"** and bracketed across at least two scenarios: (a) High-Sensible Afternoon (April 15:00) and (b) High-Latent Tropical Transition (May/October high dew point).

### 4.2 Required Indoor Design Conditions for Hotel Guest Rooms & Associated Spaces

Because the Second Floor architectural plan shows beds, sanitary fixtures, corridors, and stairs without functional room tags, indoor design conditions must be formally established by space type before load modeling:

* **Hotel Guest Rooms (Occupied):**

  * Indoor Dry-Bulb Temperature: Typically $23.0\text{–}24.0\text{ }^\circ\text{C}$ **(**$73\text{–}75\text{ }^\circ\text{F}$**)** (to be confirmed with project design criteria / Panamanian Sustainable Building Regulation RES-2022 if applicable).

  * Indoor Relative Humidity: $50\% \pm 5\%$ **RH** (maximum $\le 60\%$ RH to prevent mold/condensation in humid Azuero conditions).

  * Unoccupied / Setback Mode: Define setback temperature (e.g., $26\text{–}27\text{ }^\circ\text{C}$) and minimum dehumidification/ventilation control strategy when rooms are vacant.

* **Guest Room Bathrooms:**

  * Continuous or occupancy/interlocked mechanical exhaust to maintain **negative pressure** relative to the guest room; makeup air drawn from the conditioned guest room.

* **Interior Corridors & Circulation / Stairwells:**

  * Define whether corridors are **actively conditioned** (e.g., $24\text{–}25\text{ }^\circ\text{C}$) and **positively pressurized** relative to guest rooms (standard hospitality practice to supply corridor/makeup air and prevent odor migration) or naturally ventilated.

* **Linen / Housekeeping / Electrical / Mechanical Closets (if present on Second Floor):**

  * Confirm heat dissipation and ventilation/exhaust requirements.

## 5. Applicable RAV Requirements with Page-Level References

### 5.1 Official Legal & Regulatory Status Verification

* **Regulation:** *Reglamento de Aire Acondicionado y Ventilación para la República de Panamá (RAV)*.

* **Enacting Instrument:** **JTIA Resolution N.º 117 of December 11, 2013**, published in **Gaceta Oficial Digital N.º 27472-A of February 11, 2014** (updating prior Resolution JTIA-855 of June 9, 2010).

* **Current Status (Verified 2026-12-06):** **IN FORCE (Vigente).** Listed as an active safety regulation on the official JTIA legal portal.

* **Distinction Between Technical Amendments and Committee Resolutions:** Resolutions such as **JTIA Resolution N.º 005 of January 20, 2021** and the appointment published in **Gaceta Oficial N.º 30155 of November 7, 2024** solely designate members to the *Comité Consultivo Permanente (CCP)* for the analysis, study, and application of the RAV. They are administrative committee appointments and do **not** modify the technical requirements of Resolution 117 of 2013.

* **Related Regulation Note:** JTIA also lists the *Reglamento de Edificación Sostenible para la República de Panamá* (Resolution N.º 002 of January 13, 2023), which should be checked separately if energy-efficiency compliance is part of the academic scope.

### 5.2 Extracted Technical Requirements Applicable to a Second-Floor Hotel

*Note on PDF Pagination:* Because `RAV-Panama-2013.pdf` could not be extracted page-by-page in this environment, exact PDF page numbers are marked `[VERIFY IN LOCAL RAV-Panama-2013.pdf]` and must be filled directly from the local PDF before final submission.

| RAV Section / Table | PDF Page Number | Requirement or Numerical Value | HVAC Design Implication for Second Floor Hotel | Official Source URL | 
| ----- | ----- | ----- | ----- | ----- | 
| **General Scope & Professional Responsibility** (Introductory Articles / Ley 15 de 1959) | `[VERIFY IN LOCAL PDF]` (approx. pp. 1–3) | Mandatory minimum requirements for design and installation in new commercial/residential/institutional buildings; design and execution under licensed Mechanical Engineer / idoneous professionals. | All Second Floor hotel HVAC plans, load calculations, and specifications must meet RAV minimums and be structured for mechanical engineering sign-off. | [JTIA Legal Search](https://nube.jtiapanama.org.pa/formularios/buscador_legal_iframe.php?c=MV8zPw==) ; [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Mandatory Ventilation & Minisplit Restriction** (General Design / Ventilation clauses, items a, b, c) | `[VERIFY IN LOCAL PDF]` | (a) All regularly occupied spaces must have adequate natural or mechanical ventilation.  (b) Window or minisplit units limited to 1 indoor evaporator per room; if $\le 10.5\text{ kW}$ ($\approx 3\text{ TR}$), must appear on electrical plan.  (c) **Prohibition of minisplits** in public-use spaces or private offices/commercial spaces with $>5$ **persons** unless a **separate outdoor air ventilation system** is provided. | **Critical for Hotel Design:** If minisplits or VRF fan-coils without integral outdoor air are considered for guest rooms, corridors, or lounges, a **dedicated outdoor air system (DOAS)** or mechanical ventilation network is mandatory to supply fresh air and satisfy occupancy rules. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Fenestration / Glazing Shading Limit** (Envelope / Solar Gain clause) | `[VERIFY IN LOCAL PDF]` | Glazing area up to **75%** of total wall area permitted provided it is protected by an overhang with **Projection Factor (**$\text{FP}$**)** $> 0.5$ and floor height $\le 6\text{ m}$. | Check Second Floor hotel window-to-wall ratio and balcony/eave overhangs in architectural elevations; affects solar heat gain coefficients and shading factors in load calculations. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Section 1.2.3 — Ducts Above Ceiling** (*Ductos de Distribución*) | `[VERIFY IN LOCAL PDF]` | Minimum **30 cm (300 mm)** clear vertical space required between the underside of slabs/beams and the top of the suspended ceiling for concealed supply/return ducts (unless exposed ducts are used). | Verify floor-to-floor height and beam depth on Second Floor architectural sections; constrains maximum duct height and plenum routing. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Mechanical Ventilation Controls** (Ventilation Control clause, item b) | `[VERIFY IN LOCAL PDF]` | Every mechanical supply or exhaust ventilation system must be equipped with an **accessible control device** to reduce or shut off ventilation airflow when not required. | Include motorized dampers, VFD fan modulation, or occupancy-linked ventilation controls for unoccupied hotel guest rooms and intermittent exhaust systems. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Thermal & Vapor-Barrier Insulation** (Ducts & Cold Piping clauses) | `[VERIFY IN LOCAL PDF]` | Supply ducts passing through **unconditioned spaces** must be thermally insulated; cold piping/surfaces operating below ambient dew point must use **closed-cell insulation** of sufficient thickness to prevent condensation saturation. | Mandatory for chilled-water piping, refrigerant suction lines, and outdoor/supply ducts routed through unconditioned roof attics or ceiling plenums in high-humidity Los Santos climate. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Outdoor Air Intake Separation** (*Aberturas de admisión*) | `[VERIFY IN LOCAL PDF]` | Gravity or mechanical fresh-air intakes must be located at least **3 m (10 ft)** away from any contaminant source (chimneys, plumbing vents, streets, parking areas, or exhaust/discharge outlets). | Governs placement of Second Floor louver intakes relative to sanitary vent stacks, bathroom exhaust grilles, and adjacent street/parking zones in La Villa de Los Santos. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Table 4.3.3 — Minimum Outdoor Air for Ventilation** (*Hoteles, Moteles y Dormitorios*) | `[VERIFY IN LOCAL PDF]` (approx. p. 12–15) | Specific ventilation rates under category **"Hoteles, Moteles y Dormitorios"** (including sub-rows for guest rooms/bedrooms, meeting rooms, and bathrooms—e.g., meeting rooms listed at $2.5$ / $0.3\text{ L/s}\cdot\text{m}^2$ or $\text{cfm}$ equivalents; exact guest-room per-room/per-person row and bathroom exhaust rate must be read directly from Table 4.3.3 in local PDF). | Defines the legally binding minimum outdoor airflow ($V_{oz}$) per guest room and minimum exhaust rate per bathroom for Second Floor ventilation load calculations. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 
| **Recirculation Restriction** (Section following Table 4.3.3) | `[VERIFY IN LOCAL PDF]` | Outdoor air required by Section 4.3.3 shall not be recirculated from contaminated/exhaust zones (bathrooms/toilets). | Guest room bathroom exhaust must be ducted directly outdoors and never returned to the air-handling system. | [Gaceta Oficial 27472-A](https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf) | 

## 6. Missing Information and Decisions Still Pending

1. **ETESA Station `128-001` Raw Hourly Climate Series (Blocking Final Load Numbers):** Obtain historical hourly dry-bulb temperature ($DB$) and relative humidity ($RH$) records for Station `128-001` (Los Santos) from ETESA Hidrometeorología to compute 1.0% coincident $DB/MCWB$ design conditions and evaluate April 15:00 against full-year diurnal profiles.

2. **Exact Site Parcel Coordinates, Orientation & Elevation:** Confirm True North arrow on the Second Floor architectural plan, exact street/lot location in La Villa de Los Santos, and finished floor elevation (to confirm whether site altitude differs materially from 16 m a.s.l.).

3. **Second Floor Architectural Space Schedule & Occupancy:** Assign official room numbers, functional designations (standard single/double guest rooms, suites, corridors, linen closets, mechanical/electrical shafts), floor areas ($A_z$), and design occupant counts ($P_z$) for every space shown on the unlabeled plan.

4. **Building Envelope & Roof Assembly Details:** Confirm whether the Second Floor is the top floor beneath a roof/attic (requiring roof solar/conduction load analysis) or has a third floor above, and obtain wall, roof, and glazing U-values, SHGC, and overhang dimensions.

5. **Local Verification of `RAV-Panama-2013.pdf` Page Numbers & Table 4.3.3 Guest Room Row:** Open the local `RAV-Panama-2013.pdf` file to record exact PDF page numbers and read the exact numerical values for the *"Hoteles, Moteles y Dormitorios — Habitaciones"* and *"Baños"* rows in Table 4.3.3.

6. **Indoor Design Setpoints & Corridor Conditioning Strategy:** Formally approve target indoor $DB/RH$ for guest rooms, unoccupied setback controls, and whether interior corridors are conditioned and positively pressurized.

## 7. Complete Source List

1. **Junta Técnica de Ingeniería y Arquitectura (JTIA) — Legal Search Portal (Reglamentos de Seguridad):** Lists *Reglamento de Aire Acondicionado y Ventilación para la República de Panamá (RAV)*, Resolución JTIA N.º 117 de 11 de diciembre de 2013 (G.O. 27472-A), as a current regulation.
   URL: <https://nube.jtiapanama.org.pa/formularios/buscador_legal_iframe.php?c=MV8zPw==>

2. **Gaceta Oficial Digital N.º 27472-A (11 de febrero de 2014):** Official publication of JTIA Resolution N.º 117 of December 11, 2013, approving the RAV for the Republic of Panama.
   URL: <https://www.gacetaoficial.gob.pa/storage/gacetas/2014/02/27472_A/GacetaNo_27472a_20140211.pdf>

3. **Gaceta Oficial Digital N.º 30155 (07 de noviembre de 2024):** Official publication designating members of the *Comité Consultivo Permanente (CCP)* for the analysis, study, and application of the RAV (referencing Res. JTIA 117 of 2013 and Res. JTIA 005 of 2021).
   URL: <https://www.gacetaoficial.gob.pa/storage/gacetas/2024/11/30155/GacetaNo_30155_20241107.pdf>

4. **Cámara Panameña de la Construcción (CAPAC) — Technical Standards Repository:** Mirror of Resolution 117-2013 (*Reglamento de Aire Acondicionado y Ventilación*).
   URL: <https://capac.org/wp-content/uploads/2022/12/5-Reglamento-de-Aire-Acondicionado-y-Ventilacion-Resolucio%CC%81n-117-2013.pdf>

5. **Empresa de Transmisión Eléctrica, S.A. (ETESA) — Hidrometeorología & Transparency Reports:** Official meteorological network metadata and August 2020 Transparency Report confirming Station `128-001` (Los Santos) active data administration.
   URLs: <https://www.etesa.com.pa/> ; <https://www.etesa.com.pa/documentos/INFORME_DE_TRANSPARENCIA_AGOSTO_2020.pdf>

6. **Autoridad del Canal de Panamá (ACP) — *Estudios Hidrológicos e Hidráulicos: Cuenca Río La Villa (128) y Cuenca Río Parita (130)* (2021):** Official station catalog documenting ETESA Station `128-001` (LOS SANTOS, `7°56'27" N, 80°25'03" W`, 16 m a.s.l., 1965–2017) and regional stations `126-002` (Pocrí) and `126-010` (Valle Rico).
   URLs: <https://pancanal.com/wp-content/uploads/2021/09/LaVilla-Volumen-Hidrologia-Hidraulica.pdf> ; <https://pancanal.com/wp-content/uploads/2021/09/Parita-Volumen-Hidrologia-Hidraulica.pdf>

7. **Instituto Nacional de Estadística y Censo (INEC) — *Estaciones Meteorológicas de la República de Panamá*:** Official national station directory listing Los Santos (Cuenca 128), Guararé (Cuenca 126), and Basin 130 stations.
   URL: <https://www.inec.gob.pa/Archivos/P279107estas.pdf>

8. **Ministerio de Ambiente (MiAmbiente) — *Línea Base Cuenca Hidrográfica Río La Villa (128), Cuenca 126, y Cuenca Río Parita (130)* & *Balance Hídrico Superficial de Panamá*:** Confirms Station `128-001` (Type A, installed 1964-10-01) and monthly relative humidity/temperature monitoring in Los Santos.
   URLs: <https://cuencas.miambiente.gob.pa/wp-content/uploads/2020/08/Cuenca-Hidrografica-Rio-La-Villa-128.pdf> ; <https://cuencas.miambiente.gob.pa/wp-content/uploads/2020/08/L%C3%ADnea-Base-R%C3%ADo-Parita-130.pdf> ; <http://bdigital.binal.ac.pa/bdp/balance%20hidrico.pdf>

9. **Project Baseline Document:** `CLIMATE_AND_REGULATORY_DESIGN_BASIS_SECOND_FLOOR_REV00.md` and Site Data Addendum dated 2026-12-06.