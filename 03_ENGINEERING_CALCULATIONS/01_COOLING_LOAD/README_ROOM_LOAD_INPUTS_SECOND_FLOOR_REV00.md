# Second-floor room load input register

`ROOM_LOAD_INPUTS_SECOND_FLOOR_REV00.csv` is a traceable intake register for 35 candidate cells from the second-floor geometry audit. It is not a verified room schedule or a completed cooling-load calculation. The geometry audit also identifies 17 wall-body records; these are not room candidates and are excluded.

## Units and geometry

- Preserve candidate area and perimeter as drawing units (`u²` and `u`). Do not convert to metric or imperial units: the drawing's units conflict, and no independent dimension has anchored its scale.
- Candidate boundaries and space classifications were reconstructed or inferred from linework. Review the listed handles and flags against an approved architectural plan before treating any candidate as a room or using its area.
- A candidate façade-linework indication is not confirmation of exterior exposure. Drawing axes are not compass directions.
- `DOOR WINDOW` linework is not verified as glazing. Do not derive window dimensions, area, type, or performance from it.
- The bed/appliance and door evidence is joined by CAD handle to the supplied block-reference inventory. It is evidence of drawing objects only, not confirmation of occupancy, room use, or operation.

## Completing the register

1. Confirm room boundaries, identifiers, room use, floor inclusion, and dimensions with the responsible design source. Record the source and change the verification status only when independently checked.
2. Resolve drawing scale using a reliable, documented dimension. Until then, retain `u` and `u²`; do not populate converted dimensions.
3. Confirm façade exposure, windows, adjacent-space conditions, and construction assemblies from approved architectural schedules/details. Do not infer these from layer names.
4. Populate occupancy, lighting, equipment, indoor/outdoor design conditions, ventilation, loads, and required CFM only from approved project inputs and documented calculations. Keep unknown values blank (or occupancy as `UNKNOWN`); blank is not zero.
5. For every edited field, retain its paired `_source` and `_verification_status` columns. Do not mark the register ready for load calculation until the geometry and required inputs have been verified.

The existing `SECOND_FLOOR_ROOM_INPUT_TEMPLATE_REV00.csv` was reviewed as an input checklist. Its imperial geometry columns are intentionally not copied into this register because the CAD scale is unverified. The Excel master workbook was not modified.

See `VALIDATION_REPORT_ROOM_LOAD_INPUTS_SECOND_FLOOR_REV00.md` for automated join and completeness checks.
