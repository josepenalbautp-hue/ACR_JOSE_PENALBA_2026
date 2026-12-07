# 01 — Cooling Load Calculation

**Objective:** calculate the cooling load of the selected air-conditioned zone served within the **SECOND FLOOR of a hotel in Los Santos Province, Azuero, Panama**. Hotel use and province were confirmed by the student; exact municipality, corregimiento, address, coordinates, and altitude remain pending. Final engineering outputs shall use IP units (ft, in, °F, Btu/h, CFM, in.w.g.) after the CAD geometry unit has been anchored to a reliable architectural dimension.

## Scope and data status

- The work covers **one selected zone/system within SECOND FLOOR**, not automatically every space on the floor and not automatically one control zone for all rooms.
- Use/occupancy labels are not present in the architectural plan. Bedroom, bathroom, circulation, stair, and shaft classifications from the CAD audit are candidates and must be confirmed before assigning occupancy, ventilation rates, or internal loads.
- CAD room areas currently remain in drawing units (u²). Do not convert them to ft² or m² until the unit scale is independently confirmed.
- Corridors are excluded from the conditioned area as an initial design hypothesis only. Document transfer-air, ventilation, pressure, and exhaust consequences before finalizing exclusions.
- The Aldo DWG is a graphic/reference example only. Do not copy its project dimensions, loads, CFM, duct sizes, equipment, or routes.

## Working files

- `ROOM_LOAD_INPUTS_SECOND_FLOOR_REV00.csv`: provisional second-floor candidate register. It preserves geometry in drawing units (`u`, `u²`) and keeps unverified load/design inputs blank; see its companion README and validation report before use.
- INPUTS_ROOM_BY_ROOM.xlsx: geometry, confirmed room use, orientation, envelope, glass, occupancy, lighting, equipment, ventilation, and infiltration by room.
- LOAD_CALCULATION_REV00.xlsx: a project copy of the master workbook; never overwrite the original.
- ROOM_LOAD_SUMMARY.csv: sensible, latent, and total load by room.
- ASSUMPTIONS.md: assumptions, source, justification, responsible party, and status.

## Minimum calculation breakdown

1. Transmission through walls, ceiling/roof, floor, and partitions, using the actual adjacent condition of each surface.
2. Solar gain through glazing, orientation, shading, and the validated design hour.
3. People: sensible and latent loads by activity and design occupancy.
4. Lighting and equipment: documented input power, use factor, and schedule.
5. Outdoor air and infiltration: separate, documented airflow and sensible/latent loads without double counting.
6. Diversity and schedules only where justified.

## Mandatory controls

- Keep units consistent; do not mix ft² with m² or Btu/h with tonR without explicit conversion.
- Separate sensible, latent, and total loads.
- Do not count ventilation and infiltration twice.
- Apply roof/ceiling load only where the actual adjacent space and exposure justify it.
- Do not use area-proportional CFM as a final room-airflow allocation in place of room sensible loads.
- Do not transfer Washington, D.C. sample values or any other workbook demonstration data into the project.

**Required output:** Qs, Ql, Qt, required CFM by room, and TR = Qt/12,000, with traceable inputs and formulas.
