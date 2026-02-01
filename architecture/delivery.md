# SOP: Delivery (DOUGH-DELIVER-01)

## Goal
Format the final JSON payload for the target dashboard or API.

## Inputs
- `system_status` (from Analysis)
- `tracked_locations` (from Analysis)
- `intel_feed` (from Data Collection)

## Procedure
1.  **Validation**:
    - Ensure `gemini.md` schema is respected.
    - Check if fields are null; if so, apply default safe values.
2.  **Formatting**:
    - Construct the final JSON object.
    - Add timestamp (ISO 8601).
    - Add `meta` field with "System Pilot" version and Latency stats.
3.  **Output**:
    - Write to `final_payload.json` in `.tmp/` (for now) or return object.

## Edge Cases
- **Missing Data**: If `tracked_locations` is empty, set `system_status.label` to "DATA UNAVAILABLE" and `index_level` to 0.
