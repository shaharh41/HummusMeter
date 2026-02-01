# SOP: Analysis (DOUGH-ANALYZE-01)

## Goal
Determine the "Index Level" (1-5) and identify anomalies based on live vs. historical data.

## Logic (The "Hakirya Rule")
1.  **Normalization**:
    - For each location, retrieve `current_popularity` and `popular_times` (historical curve) for the current hour/day.
    - Calculate `Outlier Score`: `(Live - Historical_Avg) / 15` (approximating std dev as ~15-20% variance).
2.  **Aggregation**:
    - Count number of locations where `Outlier Score > 1.0` (meaning >15% busier than usual).
3.  **Scoring**:
    - **Level 1 (LOW):** 0 anomalies.
    - **Level 2 (GUARDED):** 1-2 anomalies.
    - **Level 3 (ELEVATED):** 3-4 anomalies.
    - **Level 4 (HIGH):** 5-6 anomalies OR 1 Major Alert.
    - **Level 5 (CRITICAL):** Confirmed Attack (Red Alert in Tel Aviv) + 4+ Anomalies.

## Output
- `system_status` object (Level, Label).
- `tracked_locations` enriched with analysis data.
