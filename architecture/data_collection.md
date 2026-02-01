# SOP: Data Collection (DOUGH-COLLECT-01)

## Goal
Reliably harvest "Live Busyness" and "Security Alerts" data without hitting rate limits or crashing on empty responses.

## Inputs
- **Target List:** JSON list of locations with Search Queries.
- **APIs:** Red Alert Endpoint.

## Procedure
1.  **Busyness**:
    - Iterate through the Target List.
    - Call `LivePopularTimes` with retry logic (max 3 retries).
    - If data is missing/closed, default to `0` or `null`, but log the error.
    - **Wait:** Sleep 2 seconds between Google calls to avoid IP bans.
2.  **Alerts**:
    - Poll Red Alert API.
    - Filter for "Tel Aviv" or "Gush Dan" or "Nationwide" major events for the "Intel Feed."
    - Parse raw JSON into simplified `IntelItem` format.

## Edge Cases
- **Google Ban:** If 429/Block detected, return "Status: Degraded" in system health.
- **Empty Alert Feed:** Treat as "Normal" state.
