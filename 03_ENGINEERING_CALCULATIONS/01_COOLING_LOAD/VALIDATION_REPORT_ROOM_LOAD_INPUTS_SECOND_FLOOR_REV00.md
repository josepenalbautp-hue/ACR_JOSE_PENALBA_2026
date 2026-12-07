# Validation report — second-floor room load input register

**Register:** `ROOM_LOAD_INPUTS_SECOND_FLOOR_REV00.csv`  
**Scope:** second floor only  
**Validation basis:** candidate geometry CSV, second-floor block-reference inventory, and geometry audit supplied for this task.

## Results

| Check | Result |
|---|---:|
| Candidate rows in register | 35 |
| Candidate rows in source geometry | 35 |
| Duplicate candidate IDs | 0 |
| Candidate rows missing source geometry ID, area, perimeter, or boundary references | 0 |
| Unmatched fixture/door block handles in the supplied block-reference inventory | 0 |
| Invalid numeric values in drawing-unit geometry fields | 0 |
| Invalid or converted geometry-unit values | 0 |
| Missing source or verification-status entries | 0 |
| Unsupported populated project load/design inputs | 0 |
| Required project load/design input cells left blank | 350 of 350 |

The supplied entity inventory contains block references, not every boundary line entity. Boundary handles are retained from the geometry audit, but their existence/type was not independently revalidated against a complete entity inventory in this check.

## Field status counts

Counts below cover the 31 data columns (not the paired source/status columns) across 35 rows: **1,085 field cells** total.

| Status | Count | Rule |
|---|---:|---|
| Complete | 0 | Populated and explicitly marked `VERIFIED` or `MEASURED` |
| Incomplete | 350 | Blank data value |
| Unverified | 735 | Populated, but not explicitly marked verified/measured |

The 350 incomplete cells are the ten required project inputs in each row: occupancy, lighting load, equipment load, indoor design conditions, outdoor design conditions, construction properties, ventilation requirement, sensible load, latent load, and required CFM. They are intentionally blank rather than zero or demonstration values.

The candidate areas/perimeters and supporting linework evidence are present for all 35 rows, but remain unverified: the geometry is provisional and drawing units are unverified. Classifications are inferred for 26 candidates and not verifiable for 9. Candidate-façade, window-like linework, and fixture/door evidence are also not approval of actual building conditions.

## Explicit limitations

- Drawing units are unverified; geometry remains in `u` and `u²`, with no conversions.
- Candidate boundaries are inferred or incomplete; no candidate is approved room geometry.
- Space use and occupancy are not confirmed.
- Window identities and dimensions are unverified.
- Physical dimensions/heights and construction data are missing.
- No sensible/latent loads or required CFM have been calculated.

**Conclusion:** the register passes structural/join checks, but is not ready for cooling-load calculation until geometry and project inputs are verified.
