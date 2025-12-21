# Proxy Baptism Availability Schema

This captures the exact workflow and payloads observed when querying proxy baptism availability. Reuse it programmatically to check one temple or iterate through all temple IDs.

## 1. Select the temple
```
POST https://temple-online-scheduling.churchofjesuschrist.org/api/templeInfo/setTemple
Content-Type: application/json

{
  "orgId": <templeOrgId>
}
```
Required before scheduling calls so the backend knows which temple context you’re in. Temple IDs are in `artifacts/temple_id_map.json`.

## 2. (Optional) Fetch ordinance configuration
```
GET https://temple-online-scheduling.churchofjesuschrist.org/api/templeConfig/ordinanceConfig/{templeOrgId}/PROXY_BAPTISM
```
Returns metadata (seat limits, prep steps, etc.). Use it if you need to respect per-temple rules before searching.

## 3. Query a single date
```
POST https://temple-online-scheduling.churchofjesuschrist.org/api/templeSchedule/getSessionInfo
Content-Type: application/json

{
  "sessionYear": 2025,
  "sessionMonth": 10,
  "sessionDay": 17,
  "appointmentType": "PROXY_BAPTISM",
  "templeOrgId": 4007811,
  "isGuestConfirmation": false
}
```
The response lists all sessions on that day plus remaining capacity for the requested seat counts.

## 4. Enumerate the month
```
POST https://temple-online-scheduling.churchofjesuschrist.org/api/templeSchedule/getTempleMonthlySchedule
Content-Type: application/json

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
Key fields:
- `sessionDate`: any ISO timestamp within the month you’re querying.
- `gender`: `"MALE"` or `"FEMALE"` (determines eligible slots).
- `apptMales`, `apptFemales`, `apptNeutralGuests`: number of seats you plan to book; availability is filtered accordingly.
- `isGroupAppt`: `true` for group baptisms, `false` for individual.

The response is a list of sessions (date, time, remaining seats). Iterate through it to learn how many spots are open.

## Looping over all temples
1. Read `templeOrgId` values from `artifacts/temple_id_map.json`.
2. For each ID:
   - Call `/api/templeInfo/setTemple` once.
   - Call `/api/templeSchedule/getTempleMonthlySchedule` (and optionally `/getSessionInfo`) for the dates/months you need.
   - Aggregate the `remainingSeats` per session into your report.

## Extending to other ordinances
The same schema works for initiatories, endowments, and sealings. Replace:
- `appointmentType` with `PROXY_INITIATORY`, `PROXY_ENDOWMENT`, or `PROXY_SEALING`.
- Adjust `apptMales`, `apptFemales`, `addSpouse`, `isGroupAppt` to reflect that ordinance’s rules (see captured payloads in `artifacts/network.ndjson`).

Living ordinances use the same endpoints; swap in `LIVING_ENDOWMENT`, `LIVING_SEALING`, etc., after selecting a temple.
