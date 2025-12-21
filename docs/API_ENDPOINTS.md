# API Endpoints (Burp Capture)

These endpoints are normalized from `captured_traffic/temple_scheduling_traffic`.
Dynamic values are represented as `{placeholders}`.

## App

- `GET /api/app/countries?appId={appId}&lang={lang}`
- `GET /api/app/meta?appId={appId}&id={userId}`
- `GET /api/app/recoveryMethods?appId={appId}&idToken={idToken}`
- `GET /api/app/smsCountries?appId={appId}`
- `GET /api/app/whatsAppCountries?appId={appId}`
- `POST /api/app/log`
- `POST /api/app/meta?appId={appId}`
- `POST /api/app/metrics?appId={appId}`

## Core

- `POST /api/cookies`
- `POST /api/inviteDetails`
- `POST /api/languages`
- `POST /api/shareAppointmentUrl`

## DMD

- `GET /api/dmd/temple/contact/{templeId}`
- `GET /api/dmd/temple/contactByMrn/{mrn}/{includePresidency}`
- `GET /api/dmd/temple/patronHousing/activeDiscountCodes/{mrn}/{templeId}`

## Feedback

- `GET /api/onlineSchedulingFeedback/findAllQuestions`

## TE

- `GET /api/te/recommends/status/{mrn}`

## Temples

- `GET /api/temples/{templeId}?includePresidencyNames={includePresidencyNames}`
- `GET /api/temples/{templeId}/ordinances`
- `GET /api/temples/activeOnline/{templeId}/{includeAll}`
- `GET /api/temples/languages/endowmentAvList`
- `GET /api/temples/languages/ordinanceCardsList`
- `GET /api/temples/messagingInfo/{templeId}`
- `POST /api/temples/appointment/sessions/openings`
- `POST /api/temples/appointment/sessions/search`
- `POST /api/temples/appointmentTimeHold/setHold`
- `DELETE /api/temples/appointmentTimeHold/delete/{appointmentId}/{holdId}/{releaseHold}`
- `POST /api/temples/appointments/delete`
- `POST /api/temples/appointments/save`
- `POST /api/temples/appointments/search`

## Temple Config / Info / Schedule

- `GET /api/templeInfo`
- `POST /api/templeInfo/setTemple`
- `GET /api/templeConfig/ordinanceConfig/{templeOrgId}/{appointmentType}`
- `POST /api/templeSchedule/getSessionInfo`
- `POST /api/templeSchedule/getTempleMonthlySchedule`

## TISDS

- `GET /api/tisds/temple/messageBanner/{templeId}/{lang}`

## V1

- `GET /api/v1/sessions/me`
- `GET /api/v1/users/me`
