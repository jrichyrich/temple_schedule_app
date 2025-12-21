# Temple Scheduling Reference Data

## Plan Evaluation
The existing plan focuses on dynamically capturing temple/org IDs from live HAR/NDJSON logs and reusing them in scripts. It ensures we have a seed mapping (currently 4 temples) and recognizes that appointment type constants are fixed strings embedded in the client. However, it still relies on ad-hoc inspection rather than a single canonical reference file.

## Critique & Improvements
1. **Centralized store** – consolidate temple/org mappings and appointment constants into a dedicated reference document (this file) rather than scattering them across artifacts.
2. **Refresh guidance** – document how to pull new temple IDs so contributors know how to keep the list current.
3. **Normalization** – ensure temple names are consistently formatted (e.g., "Temple" suffix) to avoid mismatched UI labels.
4. **Extensibility** – define a structure that can store additional metadata (unit numbers, contact emails) when future captures add them.
5. **Validation hooks** – describe how tooling/scripts should validate user-provided temple names against this reference data before hitting APIs.

## Temple Org IDs
| Temple Name | `templeOrgId` | Source |
|-------------|---------------|--------|
| Payson Utah Temple | 4007811 | `artifacts/temple_id_map.json`
| Provo City Center Temple | 4012416 | `artifacts/temple_id_map.json`
| Orem Utah Temple | 4124791 | `artifacts/temple_id_map.json`
| Mount Timpanogos Utah Temple | 18 | `artifacts/temple_id_map.json`

_To refresh_: run the scraper against additional temples, then parse `artifacts/temple_id_map.json` to append new rows here.

## Appointment Type Constants
Use these exact strings when populating `appointmentType` in API payloads:
- `PROXY_BAPTISM`
- `PROXY_INITIATORY`
- `PROXY_ENDOWMENT`
- `PROXY_SEALING`
- `LIVING_ENDOWMENT`
- `LIVING_SEALING`
- `LIVING_INITIATORY`
- `LIVING_BAPTISM` (if exposed)

## Gender & Party Fields
- `gender`: `"MALE"`, `"FEMALE"` (and sometimes `"UNSPECIFIED"` for neutral guests)
- `inclSelf`: `true`/`false`
- `addSpouse`: `true`/`false`
- `apptMales`, `apptFemales`, `apptNeutralGuests`: non-negative integers representing seat counts.

Scripts referencing the API schemas should import these constants rather than hard-coding ad-hoc values.
