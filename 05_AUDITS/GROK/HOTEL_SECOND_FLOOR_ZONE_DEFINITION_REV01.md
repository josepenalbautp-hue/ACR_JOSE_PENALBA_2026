# HOTEL SECOND FLOOR — ZONE DEFINITION REV01
## Engineering Review of Candidate Spaces for HVAC Service Area Definition

| Field | Value |
|-------|-------|
| Project | Hotel — La Villa de Los Santos, distrito y provincia de Los Santos, Panamá |
| Scope | SECOND FLOOR exclusively |
| Revision | REV01 (engineering review of REV00) |
| Date | 2026-12-06 |
| Architectural reference | SECOND_FLOOR_PLAN_REV02.pdf |
| Geometry support | ROOM_GEOMETRY_SECOND_FLOOR_REV00.csv (35 CELL_CANDIDATE records) |
| Entity support | SECOND_FLOOR_ENTITY_INVENTORY_REV00.csv |
| Prior document | HOTEL_SECOND_FLOOR_ZONE_DEFINITION_REV00.md |
| Companion | ROOM_LOAD_INPUT_GAPS_REV01.csv |

**Document status**  
This is a defensible zone-definition and missing-input package. It does **not** calculate loads, select CFM, size ducts, place diffusers, or select any UMA. Candidate geometries are not approved room boundaries or confirmed uses.

**Evidence rules applied**  
- Every important conclusion cites a candidate ID, entity handle, or source file.  
- Facts, inferences, and unknowns are marked separately.  
- Drawing units (u) are retained. Scale remains unverified; no conversion to m² or ft² is performed or implied.  
- No occupancy counts, room names, window areas, wall constructions, schedules, people loads, or equipment capacities are invented.

**Note on missing audit file**  
The task references `AUDIT_GEOMETRY_SECOND_FLOOR_REV00.md` and a corresponding DXF. Those files are not present in the current attachment set. Analysis is based solely on the geometry CSV, entity inventory, and the floor-plan PDF.

---

## 1. Inventory of the 35 candidate cells

| Category (from geometry CSV) | Count | Candidate IDs |
|------------------------------|-------|---------------|
| ENCLOSED_INTERIOR_CANDIDATE with bed block | 8 | R2-01, R2-05, R2-11, R2-14, R2-24, R2-25, R2-31, R2-35 |
| BATH_CANDIDATE | 10 | R2-02, R2-08, R2-09, R2-15, R2-18, R2-20, R2-22, R2-30, R2-32, R2-34 |
| CIRCULATION_CANDIDATE | 1 | R2-13 |
| STAIR_CANDIDATE | 1 | R2-26 |
| SHAFT_OR_VOID_SYMBOL_UNKNOWN_USE | 6 | R2-03, R2-06, R2-12, R2-19, R2-27, R2-28 |
| UNKNOWN | 9 | R2-04, R2-07, R2-10, R2-16, R2-17, R2-21, R2-23, R2-29, R2-33 |

**Fact:** These classifications and counts are taken directly from `ROOM_GEOMETRY_SECOND_FLOOR_REV00.csv` (`space_class` and presence of CAMA / INO-1 / LAV-2 / urinario blocks).  
**Inference:** Bed-block cells are treated as guest-room candidates; bath-block cells are treated as wet-space candidates.  
**Unknown:** Official architectural room names, approved boundaries, and design occupancy remain unconfirmed.

---

## 2. Guest-room service area — which candidates may reasonably be included

### 2.1 Guest-room candidates (primary conditioned spaces)

| ID | area_u2 | Bed fixture (entity inventory) | Private-bath pairing | Exterior façade_len_u | Geometry confidence notes |
|----|---------|--------------------------------|----------------------|-----------------------|---------------------------|
| R2-01 | 9.205 | CAMA ×1 (handle 2E1E) | R2-02 | 6.22 | Boundary mostly non-wall linework flagged |
| R2-05 | 11.330 | CAMA1.5 ×1 | R2-08 | 3.21 | — |
| R2-11 | 11.892 | CAMA ×1 | R2-09 (door detection gap) | 6.94 | LOW_RECT_FILL; boundary linework flagged |
| R2-14 | 9.060 | CAMA ×1 | R2-18 | 0.00 (interior) | — |
| R2-24 | 8.310 | CAMA ×1 | R2-22 | 3.02 | — |
| R2-25 | 9.155 | CAMA ×1 | R2-20 | 2.71 | — |
| R2-31 | 10.023 | CAMA1.5 ×1 | R2-32 | 3.63 | — |
| R2-35 | 9.013 | CAMA1B ×1 (handle 2E1C) | R2-34 | 7.21 | USES_INFERRED_CLOSURE |

**Fact:** Each of the eight cells contains at least one bed block recorded in the entity inventory.  
**Inference:** These eight cells form the most defensible set of guest-room candidates for a hotel HVAC service area.  
**Unknown:** Official occupancy (persons per room), furniture layout beyond the bed block, and whether any room is a suite or accessible unit.

### 2.2 Private-bath candidates paired with guest rooms

| ID | area_u2 | Fixtures | Paired room | Door evidence | Notes |
|----|---------|----------|-------------|---------------|-------|
| R2-02 | 1.950 | INO-1 + LAV-2 | R2-01 | Yes | — |
| R2-08 | 2.186 | INO-1 + LAV-2 | R2-05 | Yes | LOW_RECT_FILL |
| R2-09 | 1.387 | INO-1 + LAV-2 | R2-11 | Geometry doors_count = 0; corridor adjacency and entity doors imply connection | Detection gap; confirmation required |
| R2-18 | 1.800 | INO-1 + LAV-2 | R2-14 | Yes | — |
| R2-20 | 1.800 | INO-1 + LAV-2 | R2-25 | Yes | — |
| R2-22 | 1.800 | INO-1 + LAV-2 | R2-24 | Yes | — |
| R2-32 | 2.277 | INO-1 + LAV-2 | R2-31 | Yes | — |
| R2-34 | 2.277 | INO-1 + LAV-2 | R2-35 | Yes | — |

**Inference:** These eight baths are the private wet spaces of the guest-room candidates and should be considered part of the same service area for transfer-air and exhaust planning.  
**Unknown:** Exact undercut or transfer-grille requirements; whether any bath has a window (window_status = NOT_VERIFIABLE).

### 2.3 Public / service bath candidates

| ID | area_u2 | Fixtures | Access | Inference |
|----|---------|----------|--------|-----------|
| R2-15 | 1.588 | INO-1 + LAV-2 | Door only to R2-13 | Public or service bath |
| R2-30 | 4.380 | INO-1 + LAV-2 + urinario | Door only to R2-13 | Larger public/service bath |

These two cells are **not** paired with a guest-room bed cell. They should be treated as satellite wet spaces requiring dedicated exhaust; they need not receive the same supply-air volume as sleeping rooms.

### 2.4 Circulation, stair, shafts, and residual unknowns

- **R2-13 (CIRCULATION_CANDIDATE)** — area_u2 = 71.511, 13 recorded door openings, exterior façade_len_u = 11.0. Primary corridor serving the guest-room candidates.  
- **R2-26 (STAIR_CANDIDATE)** — area_u2 = 12.38, parallel linework consistent with treads, doors to R2-13. Vertical continuity **NOT_VERIFIED**.  
- **Shaft / X-symbol cells (R2-03, R2-06, R2-12, R2-19, R2-27, R2-28)** — diagonal symbols, no fixtures. Use (duct, plumbing, elevator, void) is **NOT_VERIFIABLE**. Vertical continuity **NOT_VERIFIED**.  
- **UNKNOWN cells (R2-04, R2-07, R2-10, R2-16, R2-17, R2-21, R2-23, R2-29, R2-33)** — no fixtures, mostly SMALL_CELL or NO_DOOR_DETECTED. Function unknown; do not invent use.

---

## 3. Proposed HVAC service-area boundary (conceptual)

**Primary guest-room service area (recommended first boundary)**  
The eight guest-room candidates + their eight private baths:

R2-01 + R2-02,  
R2-05 + R2-08,  
R2-11 + R2-09,  
R2-14 + R2-18,  
R2-24 + R2-22,  
R2-25 + R2-20,  
R2-31 + R2-32,  
R2-35 + R2-34.

**Outside the primary service area (initial proposal)**  
- R2-13 (corridor) — see Section 5  
- R2-26 (stair)  
- All six shaft/X cells  
- The nine UNKNOWN cells  
- Public baths R2-15 and R2-30 (satellite exhaust spaces)

**Assumptions that require explicit confirmation from the architect or professor**  
1. That the eight bed cells are in fact guest rooms (not staff rooms, storage, or other).  
2. That the private-bath pairings above are correct and that R2-09 is the bath of R2-11.  
3. That no additional guest rooms exist among the UNKNOWN cells.  
4. That the second floor is the uppermost occupied floor or that roof/ceiling conditions above are known.  
5. That the corridor is intended to remain unconditioned or only transfer-air served.

---

## 4. Single HVAC system versus single thermal control zone

These two concepts must be kept separate.

| Concept | Meaning in this project | Recommendation |
|---------|-------------------------|----------------|
| Single HVAC system | One air-handling unit (or one chilled-water / refrigerant plant) serving multiple terminal spaces | Conceptually acceptable for a floor of this size, provided terminal control is provided |
| Single thermal control zone | One thermostat / one setpoint controlling the entire floor | **Not recommended** |

**Why individual (or small-group) thermal control is required even under a common system**  
- Guest rooms have independent occupancy (check-in / check-out). A room that is empty must not be forced to the same temperature trajectory as an occupied room.  
- Exterior façade lengths differ (0.00 to 7.21 drawing units). Solar and conduction peaks will not coincide.  
- Private baths need exhaust-dominated treatment, not the same supply volume as the sleeping area.  
- A pure single-zone constant-volume system would over-cool some rooms and under-cool others and cannot respect unoccupied setbacks.

**Acceptable architectures under a common system (conceptual only)**  
- Multi-zone VAV with zone dampers and local thermostats.  
- Fan-coil or VRF terminals per room (or per room pair), with a central plant or DOAS.  
- Any arrangement that gives each guest room (or small group of rooms) independent temperature control.

No equipment is selected here. The point is only that “one UMA” does **not** mean “one thermostat for the whole floor.”

---

## 5. Corridor (R2-13) — implications of exclusion from direct cooling

**First-pass recommendation (unchanged from REV00):**  
Exclude R2-13 from active cooling supply (no dedicated supply diffusers counted in the guest-room load sum).

**What exclusion does *not* eliminate**  
- Transmission and solar loads on the corridor’s exterior façade (façade_len_u = 11.0) still exist and transfer heat to adjacent rooms through demising walls and doors.  
- Outdoor-air and exhaust balance for the floor must still be closed.  
- Pressure relationships between rooms, corridor, and stairs remain design requirements.

**Consequences that must be engineered later**

| Issue | Consequence if corridor is unconditioned |
|-------|------------------------------------------|
| Transfer / return air | Guest-room doors and undercuts become the primary return or transfer path. Undercut or transfer-grille sizing depends on room CFM (not yet known). |
| Ventilation | Outdoor air may be introduced at the UMA and distributed to rooms; the corridor may act only as a transfer plenum if fire and code ratings allow. |
| Extraction | Public baths (R2-15, R2-30) require dedicated exhaust; corridor pressure (positive or negative relative to rooms) must be defined. |
| Door operation | Frequent door opening couples the room air mass to the corridor; inter-zone heat transfer is real even if the corridor has no supply. |
| Code / comfort | Applicable corridor ventilation and temperature criteria (local or ASHRAE-derived) must be checked before final exclusion. |

If the architect or professor later requires the corridor to be conditioned, it becomes either a separate thermal zone or a sub-zone of the same system with its own control point.

---

## 6. Exhaust, ventilation, transfer air and pressure relationships

| Space type | Likely treatment | Pressure / transfer notes |
|------------|------------------|---------------------------|
| Guest rooms (8) | Supply air + return or transfer | Prefer slight positive or neutral relative to corridor to limit infiltration of corridor air |
| Private baths (8) | Exhaust-dominated; transfer air from room under door | Negative relative to guest room |
| Public baths (R2-15, R2-30) | Dedicated exhaust; make-up from corridor or transfer | Negative relative to corridor |
| Corridor (R2-13) | No direct supply in first pass; possible transfer/return path | Intermediate pressure plane |
| Stair (R2-26) | Usually unconditioned; life-safety pressurization may override | Vertical continuity and smoke-control requirements **NOT_VERIFIED** |
| Shafts / X cells | Exclude until function declared | If they become HVAC shafts they are distribution, not conditioned rooms |

All of the above are conceptual relationships. No CFM values are assigned.

---

## 7. Constraints on UMA location and duct routing (qualitative only)

- No cell has been declared a technical or mechanical room. Empty-looking or UNKNOWN cells (e.g., R2-04, R2-07, R2-10, R2-29, R2-33) **must not** be assumed to be equipment rooms.  
- Shaft cells with X symbols are candidates for vertical distribution, but their function is unconfirmed; they cannot be counted as available riser space until the designer of record declares them.  
- The corridor (R2-13) is the only large continuous space that could serve as a horizontal distribution path, but using it as a return plenum has fire, acoustic and pressure implications that require explicit acceptance.  
- Exterior façade and stair locations constrain possible outdoor-air intake and relief positions; true north and site context are still missing.  
- Any UMA placement (roof, adjacent floor, or on-floor closet) is outside the evidence of the current second-floor plan and is therefore **not decided** in this document.

---

## 8. Data that still block any numerical load calculation

Priority-1 gaps (must be closed before any accepted load number):

1. Verified scale / unit conversion factor.  
2. Floor-to-ceiling and floor-to-floor heights.  
3. True-north or project-north reference.  
4. Window and exterior-door schedules (areas, U/SHGC, shading).  
5. Exterior wall and roof/ceiling constructions or U-factors.  
6. Outdoor design DB/WB (or humidity ratio) for La Villa de Los Santos / Azuero.  
7. Indoor design DB and RH for guest rooms.

Priority-2 and -3 gaps (occupancy, lighting, equipment, ventilation rates, corridor decision, shaft function, stair continuity, system concept) are listed cell-by-cell in the companion CSV.

Until Priority-1 items are supplied from primary sources, **no cooling load, CFM, or UMA capacity is accepted**.

---

## 9. Document control and next step

| Item | Value |
|------|-------|
| Revision | REV01 |
| Supersedes | HOTEL_SECOND_FLOOR_ZONE_DEFINITION_REV00.md |
| Companion CSV | ROOM_LOAD_INPUT_GAPS_REV01.csv (one row per candidate cell) |
| Next expected action | Architect / professor confirmation of room uses, scale, heights, north, envelope and design conditions; then independent load calculation from primary data only |

**End of HOTEL_SECOND_FLOOR_ZONE_DEFINITION_REV01.md**
