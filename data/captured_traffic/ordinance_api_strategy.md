# Ordinance Search API Strategy

Goal: document every request needed so a script/app can offer users flexible search filters (temple selection, ordinance type, date range, party size, group vs individual, gender) and then call the church scheduling APIs programmatically.

## 1. Catalog required inputs
- `templeOrgId`: map of temple names to org IDs (seeded via `artifacts/temple_id_map.json`; extend by calling `/api/templeInfo/setTemple` + `/api/templeInfo` per temple).
- `appointmentType`: proxy (`PROXY_BAPTISM`, `PROXY_INITIATORY`, `PROXY_ENDOWMENT`, `PROXY_SEALING`) and living (`LIVING_*`) constants.
- Date filters: target day (`sessionYear/month/day`) and month range (`month`, `year`, `sessionDate`).
- Party composition: gender, `inclSelf`, `addSpouse`, `apptMales`, `apptFemales`, `apptNeutralGuests`, `isGroupAppt`.

## 2. Record base workflow per temple
1. `POST /api/templeInfo/setTemple {"orgId": ...}`.
2. `GET /api/templeConfig/ordinanceConfig/{templeOrgId}/{appointmentType}` (fetch rules/limits).
3. `POST /api/templeSchedule/getSessionInfo` for day-level checks.
4. `POST /api/templeSchedule/getTempleMonthlySchedule` for month-wide availability.
5. Capture response fields (session IDs, start/end times, remaining seats) for later presentation.

## 3. Document reusable request templates
For each endpoint above, store the required headers, JSON schema, and meaning of each field so code can assemble payloads from user-selected filters.

## 4. Enumerate search scenarios
- Single temple vs “All temples” (loop through ID list).
- Single ordinance vs multi-select (loop appointmentType array).
- Date picker vs date range (iterate months, filter responses to requested dates).
- Party variations (solo, spouse, groups) with validation using ordinance config data.

## 5. Organize documentation artifacts
- `docs/baptism_availability_schema.md`: baseline example.
- New consolidated schema doc describing each endpoint, JSON fields, and sample payloads per ordinance.
- Table linking user-facing filters → payload attributes.
- Instructions for refreshing temple ID list.

Deliverable: a schema/reference doc the engineering team can hand to developers so they can wire a CLI/web app that surfaces the captured API functionality.

## Critique & Improvements
1. **Missing auth/session handling guidance** – add notes on preserving the authenticated Playwright session or capturing auth tokens/cookies so scripted calls can reuse them without manual login.
2. **Response schema detail** – document the exact fields returned by `getSessionInfo`/`getTempleMonthlySchedule` (e.g., `sessionId`, `remainingSeats`, `allowGuests`) so downstream code knows what to parse.
3. **Rate limiting/error handling** – include guidance on pacing requests, retry logic, and interpreting common HTTP errors to avoid throttling or silent failures when querying many temples.
4. **Parameter validation rules** – describe how to validate user inputs (e.g., allowed `appointmentType` per temple from ordinance config, maximum guests) to prevent sending invalid payloads.
5. **Extensibility for future ordinances/features** – plan for storing ordinance metadata in a structured format (JSON/YAML) so adding new appointment types or filters doesn’t require rereading raw captures each time.
