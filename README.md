# Temple Schedule App

This project contains the tools, specifications, and data analysis for building a temple scheduling application.

## Project Structure

The project is organized into the following architecture to support a modern full-stack application:

### `/backend`
Contains the server-side logic and API specifications.
- **`openapi/`**: The Source of Truth for API definitions.
    - `openapi_from_traffic.json`: The sanitized API specification generated from actual web traffic.
    - `openapi.yaml`: The initial draft specification.
- **`tests/`**: Backend-specific tests (e.g., API endpoint verification).

### `/frontend`
Placeholder for the future web and mobile user interface (e.g., React, React Native, or similar).

### `/data`
Contains raw data and captured traffic used for analysis and reverse engineering.
- **`captured_traffic/`**: Traffic logs, summaries, and raw JSON samples from the target application.

### `/docs`
Documentation and reference materials.
- `temple_list.md`: A comprehensive list of 387+ temples and their IDs extracted from reference data.
- `temple_ids.txt`: Notes on confirmed IDs found in active traffic.
- `API_ENDPOINTS.md`: Markdown summary of identified endpoints.

### `/scripts`
Utility scripts used for data processing, parsing, and migration.
- `api_endpoints.py`: Helper script for parsing captured traffic XML/logs.

## Getting Started

1.  Review the **API Specification** in `backend/openapi/openapi_from_traffic.json`.
2.  Check `docs/temple_list.md` for valid Temple IDs to use in requests.
3.  Implement the backend logic to match the defined OpenAPI spec.