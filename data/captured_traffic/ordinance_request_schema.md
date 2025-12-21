# Temple Ordinance Request Schema

Reference for scripting searches across temples and ordinances. It incorporates captured payloads plus the improvements identified in the critique.

## 0. Authentication & Session Handling
- The site relies on authenticated browser sessions (Playwright/Chromium). Capture the session cookies (e.g., `SESSION`, `XSRF-TOKEN`) after manual login and reuse them when issuing HTTP requests via a script.
- Keep the `referer` header aligned with the UI URL (e.g., `https://temple-online-scheduling.churchofjesuschrist.org/?locale=en&noCache=…`).
- If tokens expire, rerun the Playwright flow to refresh cookies before sending more API calls.

## 1. Core Endpoints
| Step | Method | URL | Purpose |
|------|--------|-----|---------|
| Temple select | POST | `/api/templeInfo/setTemple` | Set context to a specific `templeOrgId`. |
| Ordinance config | GET | `/api/templeConfig/ordinanceConfig/{templeOrgId}/{appointmentType}` | Read capacity rules and validations. |
| Day availability | POST | `/api/templeSchedule/getSessionInfo` | Fetch sessions for a specific date. |
| Month availability | POST | `/api/templeSchedule/getTempleMonthlySchedule` | Enumerate sessions across a month given party composition. |

## 2. Request Payload Schemas
### 2.1 POST `/api/templeInfo/setTemple`
```json
{
  "orgId": 4007811
}
```
- `orgId`: integer temple identifier (see `artifacts/temple_id_map.json`).

### 2.2 POST `/api/templeSchedule/getSessionInfo`
```json
{
  "sessionYear": 2025,
  "sessionMonth": 10,
  "sessionDay": 17,
  "appointmentType": "PROXY_BAPTISM",
  "templeOrgId": 4007811,
  "isGuestConfirmation": false
}
```
Fields:
- `appointmentType`: one of `PROXY_BAPTISM`, `PROXY_INITIATORY`, `PROXY_ENDOWMENT`, `PROXY_SEALING`, or the `LIVING_*` equivalents.
- `isGuestConfirmation`: `false` for discovery queries.

### 2.3 POST `/api/templeSchedule/getTempleMonthlySchedule`
```json
{
  "sessionDate": "2025-11-18T01:10:57.408Z",
  "month": 10,
  "year": 2025,
  "templeOrgId": 4007811,
  "appointmentType": "PROXY_BAPTISM",
  "gender": "MALE",
  "inclSelf": true,
  "addSpouse": false,
  "apptMales": 0,
  "apptFemales": 0,
  "apptNeutralGuests": 0,
  "isGroupAppt": true
}
```
Field guidance:
- `sessionDate`: ISO timestamp within the targeted month; can reuse current timestamp.
- `gender`: values `"MALE"`, `"FEMALE"`, or `"UNSPECIFIED"` (seen for neutral guests).
- `appt*`: counts of party members; map user inputs accordingly.
- `isGroupAppt`: `true` to look for group slots; `false` for individual bookings.

### 2.4 GET `/api/templeConfig/ordinanceConfig/{templeOrgId}/{appointmentType}`
No body. Use the JSON response to enforce limits (max guests, allowed genders, etc.).

## 3. Response Schemas (Key Fields)
### `getSessionInfo`
Sample fields extracted from HAR:
- `sessionId` (string)
- `sessionDate` (ISO timestamp)
- `remainingSeats` (integer)
- `maxGroupSize`, `allowGuests`
- `ordinanceType`
Use these to show exact openings and to validate that the requested party fits.

### `getTempleMonthlySchedule`
Returns an array of sessions. Each session includes:
- `sessionDate` and `sessionTime`
- `remainingSeats`
- `remainingMaleSeats`, `remainingFemaleSeats`
- `sessionId`
- `isGroupSession`
Filter by user-selected date range and surface seat counts in the UI.

### `ordinanceConfig`
Important fields:
- `allowedGenders`
- `maxGuests`, `maxGroupGuests`
- `requiresRecommendation`, `requiresEscort`
Store these per temple/ordinance to drive UI validation.

## 4. Input Validation Rules
- Ensure `appointmentType` is available for the selected temple by checking the `appointmentTypes` array from `GET /api/templeInfo` or ordinance config.
- Enforce guest limits using the `ordinanceConfig` data before issuing availability calls.
- Validate date ranges (no past dates; future range limited by returned schedule).
- Block conflicting combinations (e.g., `addSpouse` only when ordinance supports it).

## 5. Error Handling & Throttling
- On HTTP 401/403, refresh authentication cookies.
- When querying “All temples,” stagger requests (e.g., 300–500 ms delay) to avoid rate limits surfaced via `429` or server timing headers.
- Log and surface `x-vcap-request-id` from responses to aid debugging with support teams.

## 6. Mapping UI Filters → Payload Fields
| UI Filter | Payload Field(s) |
|-----------|------------------|
| Temple | `orgId`, `templeOrgId` |
| Ordinance type | `appointmentType` |
| Date range | `sessionYear/month/day`, `month`, `year`, `sessionDate` |
| Gender | `gender` (monthly), inferred party composition |
| Include spouse | `addSpouse`, increment `apptMales`/`apptFemales` |
| Guests count | `apptNeutralGuests` |
| Group vs individual | `isGroupAppt` |

## 7. Extending to Other Ordinances
To add initiatories, endowments, sealings, or living ordinances, reuse the same schema with a different `appointmentType` and party composition, referencing captured payloads in `artifacts/network.ndjson` for examples.

## 8. Maintaining Temple Metadata
- Periodically rerun the scraper to refresh `artifacts/temple_id_map.json`.
- Consider exporting temple metadata into a structured JSON file (name, org ID, default phone/email) so the app can seed dropdowns without re-querying.
