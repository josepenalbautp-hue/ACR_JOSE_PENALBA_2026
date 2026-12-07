# HOTEL SECOND FLOOR — ZONE DEFINITION REV00

**Project:** Hotel, Provincia de Los Santos, Azuero, Panamá  
**Scope:** SECOND FLOOR exclusively  
**Document status:** Applied zoning proposal from geometry + entity evidence. No load, CFM, duct size, or UMA capacity has been calculated or accepted.  
**Sources used:**
- SECOND_FLOOR_PLAN_REV02.pdf (visual layout, section marks A-A / B-B)
- ROOM_GEOMETRY_SECOND_FLOOR_REV00.csv (cell candidates, areas in drawing units, adjacencies, facade lengths, review flags)
- SECOND_FLOOR_ENTITY_INVENTORY_REV00.csv (block instances: CAMA variants, INO-1, LAV-2, urinario, doors, stair symbols)

**Hard constraints observed:**
- Drawing units (u) are retained. Scale is **not verified** (INSUNITS=1 declares inches; geometry notes “1u=1m INFERRED not verified”). No conversion to ft² or m² is performed or implied as authoritative.
- No official room names or occupancy schedules appear in the source drawings or inventories. All space-class assignments are **inferred** from fixture blocks, hatch, diagonal symbols, and adjacency patterns.
- No UMA capacity, airflow, or duct sizing is proposed.

---

## 1. Classification of candidate cells

### 1.1 Guest-room candidates (ENCLOSED_INTERIOR_CANDIDATE + bed block)

These cells contain at least one bed block (CAMA / CAMA1.5 / CAMA1B) and are treated as the primary conditioned occupied spaces.

| Cell ID | area_u2 | Bed fixture | Private-bath pairing (via door) | Exterior facade_len_u | Notes / status |
|---------|---------|-------------|---------------------------------|-----------------------|----------------|
| R2-01 | 9.205 | CAMA ×1 | R2-02 | 6.22 | Inferred guest room; doors to bath + corridor |
| R2-05 | 11.330 | CAMA1.5 ×1 | R2-08 | 3.21 | Inferred guest room |
| R2-11 | 11.892 | CAMA ×1 | R2-09 (geometry door count = 0; adjacency and corridor list indicate connection) | 6.94 | Door detection incomplete; still classified as room by bed + corridor adjacency |
| R2-14 | 9.060 | CAMA ×1 | R2-18 | 0.00 | Interior room (no exterior facade recorded) |
| R2-24 | 8.310 | CAMA ×1 | R2-22 | 3.02 | Inferred guest room |
| R2-25 | 9.155 | CAMA ×1 | R2-20 | 2.71 | Inferred guest room |
| R2-31 | 10.023 | CAMA1.5 ×1 | R2-32 | 3.63 | Inferred guest room |
| R2-35 | 9.013 | CAMA1B ×1 | R2-34 | 7.21 | Inferred guest room; largest recorded facade |

**Count:** 8 guest-room candidates.  
**Status:** All classifications are **INFERRED** from bed blocks present in the entity inventory and geometry class_basis. Occupancy (persons, schedule) is **NOT_VERIFIABLE**.

### 1.2 Private-bath candidates paired with guest rooms

| Cell ID | area_u2 | Fixtures | Paired room | Door evidence | Status |
|---------|---------|----------|-------------|---------------|--------|
| R2-02 | 1.950 | INO-1 + LAV-2 | R2-01 | Yes (to R2-01) | INFERRED private bath |
| R2-08 | 2.186 | INO-1 + LAV-2 | R2-05 | Yes (to R2-05) | INFERRED private bath |
| R2-09 | 1.387 | INO-1 + LAV-2 | R2-11 | Geometry reports 0 doors; corridor lists R2-11 adjacency | INFERRED; door detection gap |
| R2-18 | 1.800 | INO-1 + LAV-2 | R2-14 | Yes (to R2-14) | INFERRED private bath |
| R2-20 | 1.800 | INO-1 + LAV-2 | R2-25 | Yes (to R2-25) | INFERRED private bath |
| R2-22 | 1.800 | INO-1 + LAV-2 | R2-24 | Yes (to R2-24) | INFERRED private bath |
| R2-32 | 2.277 | INO-1 + LAV-2 | R2-31 | Yes (to R2-31) | INFERRED private bath |
| R2-34 | 2.277 | INO-1 + LAV-2 | R2-35 | Yes (to R2-35) | INFERRED private bath |

### 1.3 Public / service bath candidates (open to circulation only)

| Cell ID | area_u2 | Fixtures | Adjacent via door | Status |
|---------|---------|----------|-------------------|--------|
| R2-15 | 1.588 | INO-1 + LAV-2 | R2-13 only | INFERRED public/service bath |
| R2-30 | 4.380 | INO-1 + LAV-2 + urinario | R2-13 only | INFERRED public/service bath (larger; urinal present) |

### 1.4 Circulation

- **R2-13** — CIRCULATION_CANDIDATE, area_u2 = 71.511, 13 door openings recorded, contains stair-related dynamic blocks (A$C1E3A252D ×4) and one chair. This is the primary corridor / lobby-like space serving the guest rooms. Exterior facade_len_u = 11.0 (drawing axes −X and +X).

### 1.5 Stairs

- **R2-26** — STAIR_CANDIDATE, area_u2 = 12.38. Parallel furniture/linework spacing consistent with stair treads; doors to R2-13. Exterior facade present. Vertical continuity to other floors is **NOT_VERIFIED**.

### 1.6 Shafts / voids marked with X (diagonal symbols)

These cells contain corner-to-corner diagonal linework and no fixtures. Use (duct shaft, plumbing chase, elevator, pure void) is **NOT_VERIFIABLE**. Vertical continuity across levels is **NOT_VERIFIED**.

| Cell ID | area_u2 | Notes |
|---------|---------|-------|
| R2-03 | 6.321 | Larger; exterior facade present |
| R2-06 | 0.562 | Small |
| R2-12 | 9.840 | Larger; adjacent to corridor and R2-14 |
| R2-19 | 1.530 | Small |
| R2-27 | 2.400 | Adjacent to stairs |
| R2-28 | 0.630 | Small |

**Recommendation:** Exclude from conditioned floor area and from supply-air calculation until the designer of record declares the vertical function and whether the shaft is open, fire-stopped, or contains active HVAC elements.

### 1.7 Residual UNKNOWN / small cells

R2-04, R2-07, R2-10, R2-16, R2-17, R2-21, R2-23, R2-29, R2-33 and similar cells lack fixtures and clear function. Most are flagged SMALL_CELL or NO_DOOR_DETECTED. Treat as non-conditioned or residual until further information is supplied. Do not invent use.

---

## 2. Proposed service zone for a single UMA (conceptual)

**Primary zone for one UMA (guest-room cluster):**  
All 8 guest-room candidates (R2-01, R2-05, R2-11, R2-14, R2-24, R2-25, R2-31, R2-35) together with their private baths (R2-02, R2-08, R2-09, R2-18, R2-20, R2-22, R2-32, R2-34).

**Rationale:**  
- Homogeneous use (sleeping + private wet spaces).  
- Shared corridor (R2-13) provides a natural collection path for return or transfer air.  
- Public baths (R2-15, R2-30) and stairs (R2-26) can be treated as satellite spaces with independent exhaust or transfer, not necessarily full cooling supply from the same UMA.

**Explicitly outside the primary conditioned zone (initial proposal):**
- R2-13 circulation (see Section 3)
- R2-26 stairs
- All SHAFT_OR_VOID cells listed in 1.6
- Residual UNKNOWN cells

This is a **zoning proposal only**. It does not constitute acceptance of any particular UMA model, capacity, or duct layout.

---

## 3. Treatment of corridors (R2-13)

**Recommendation for first-pass load calculation:**  
Exclude R2-13 from active cooling supply (no dedicated supply diffusers counted in the room load sum).

**Consequences that must be addressed later:**

| Aspect | Consequence if corridor is unconditioned |
|--------|------------------------------------------|
| Transfer air | Guest-room doors and undercuts become the primary path for return/transfer. Door undercut or transfer grille sizing must be verified once CFM is known. |
| Ventilation / outdoor air | Outdoor-air introduction and exhaust balance still required for the floor; corridor may serve as a plenum or transfer path only if code and fire ratings allow. |
| Extraction | Public baths and any kitchenette/service spaces need dedicated exhaust; corridor pressure relationship (positive/negative) must be defined. |
| Peak load timing | Corridor solar and transmission loads (facade_len_u = 11.0) still exist and affect adjacent rooms through walls and doors; they are not eliminated by “excluding” the corridor from supply. |
| Comfort & code | Local comfort criteria and any applicable Panamanian or ASHRAE-derived ventilation rates for corridors must be checked before final exclusion. |

If the designer later decides the corridor must be conditioned, it is added as a separate zone or as part of the same UMA with its own thermostat/zone damper strategy.

---

## 4. Treatment of baths, stairs and X-spaces

| Space type | Proposed HVAC treatment (conceptual) | Justification |
|------------|---------------------------------------|---------------|
| Private baths (paired) | Exhaust only (or very low supply + high exhaust). Load is dominated by people, lighting and moisture; sensible cooling is secondary. | Standard hotel practice; avoids over-cooling wet spaces. |
| Public baths (R2-15, R2-30) | Dedicated exhaust; possible small make-up from corridor. | Contains urinal (R2-30); higher moisture and odor load. |
| Stairs (R2-26) | Usually unconditioned or minimal; pressurization or smoke-control requirements may override. Vertical continuity **NOT_VERIFIED**. | Stair pressurization is a life-safety issue, not a comfort-cooling issue. |
| X-marked shafts | Exclude from floor area and from load until function is declared. If they prove to be HVAC shafts, they become part of the distribution system, not a conditioned room. | Diagonal symbols + zero fixtures → non-occupied. |

---

## 5. Single-UMA feasibility and control implications

A single UMA serving the eight guest rooms + private baths is **conceptually feasible** for a small hotel floor of this size, provided the following control and operational realities are accepted:

1. **Occupancy diversity**  
   Guest rooms will have independent check-in/check-out and different occupied/unoccupied states. A single thermostat or a single zone damper bank cannot optimally serve rooms that are empty versus fully occupied.  
   **Minimum mitigation:** zone dampers or fan-coil / VRF terminal units per room (or per pair of rooms), with the central UMA providing only primary air or chilled water.

2. **Schedule diversity**  
   Peak solar and occupancy do not coincide for all orientations. Exterior façade lengths differ (0.00 to 7.21 drawing units). A single supply-air temperature setpoint will over-cool some rooms and under-cool others at certain hours.

3. **Wet-space vs. dry-space**  
   Private baths need exhaust, not the same supply-air volume as the sleeping area. Transfer air under the bathroom door is the usual path; this must be quantified once room CFM is known.

4. **Corridor interaction**  
   If the corridor remains unconditioned, the UMA return path and outdoor-air balance must be engineered so that guest-room doors do not become uncontrolled leakage paths that defeat the intended zone pressures.

**Conclusion on single UMA:**  
Acceptable as a first architectural zoning decision, but **only if** terminal-level control (dampers, FCUs, or VRF) or at least multi-zone dampers are later provided. A pure single-zone constant-volume system is **not** recommended for this layout.

---

## 6. Exact data still missing before any thermal-load calculation

The following items are required before a numerical load (sensible or latent) can be accepted. Items are listed in priority order for the second-floor guest zone.

### Geometry & scale
- Verified drawing scale / conversion factor (current unit_status is “INFERRED not verified”).
- Floor-to-floor and floor-to-ceiling heights for every space class (height_u and height_status currently NOT_VERIFIABLE).
- Confirmed window and door schedules (area, U-value or SHGC, shading, orientation relative to true north). North is currently “NOT_VERIFIABLE (no north symbol/geodata)”.

### Construction & envelope
- Wall, roof/ceiling and floor construction assemblies (or at least U-factors) for exterior and demising walls.
- Roof type and any attic or ceiling plenum above the second floor.
- Exterior colour / absorptance if CLTD or similar methods are used.

### Design conditions (Los Santos / Azuero)
- Outdoor design dry-bulb, wet-bulb (or humidity ratio) for the chosen risk level.
- Indoor design DB, RH (or WB) for guest rooms and for any conditioned public spaces.
- Daily range and any altitude or coastal correction applicable to the site.

### Internal loads
- Official or design occupancy (persons) per guest room and for public baths.
- Lighting power density or fixture schedule.
- Equipment / appliance loads (mini-bar, TV, hair-dryer, etc.) if any.
- Occupancy and lighting schedules (or diversity factors).

### Ventilation & exhaust
- Outdoor-air rates required by applicable code or owner standard (per person or per area).
- Exhaust rates for private and public baths.
- Any kitchenette or laundry on the floor (none currently identified).

### System assumptions
- Whether the corridor is to be conditioned or only transfer air is used.
- Supply-air temperature and any reheat strategy.
- Presence or absence of dedicated outdoor-air system (DOAS).

Until the items above are supplied and verified against primary sources, **no numerical cooling load, CFM, or UMA capacity is accepted**.

---

## Document control

| Field | Value |
|-------|-------|
| Revision | REV00 |
| Date | 2026-12-06 |
| Basis | Geometry CSV + Entity inventory + floor-plan visual |
| Next expected deliverable | ROOM_LOAD_INPUT_GAPS_REV00.csv (companion) and, after data supply, independent load recalculation |

**End of HOTEL_SECOND_FLOOR_ZONE_DEFINITION_REV00.md**
