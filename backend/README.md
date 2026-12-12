# Backend API

This directory contains the server-side logic and specifications for the Temple Schedule App.

## Directory Structure

- **`openapi/`**: API definitions.
    - `openapi_from_traffic.json`: The authoritative API spec generated from traffic.
- **`data/`**: Static data and resources used by the application.
    - `temples.json`: A machine-readable list of 387+ temples and their IDs.
- **`tests/`**: Backend verification tests.

## Reference Data

Valid `templeId` values are required for many endpoints (e.g., `GET /api/templeInfo/contacts/{templeId}`).

- **For Developers:** See `../docs/temple_list.md` for a human-readable table of IDs.
- **For Application Logic:** Import `data/temples.json` to validate IDs or look up names programmatically.

## Local checks

Run these commands from the repository root with Python 3.12 or 3.14.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements-dev.txt
python -m pytest -q
python -m uvicorn backend.app.main:app
```

The tests use the bundled temple directory and recorded API paths. HTTP responses for session queries are mocked, so no account or live booking is needed.
