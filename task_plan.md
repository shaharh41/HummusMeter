# Task Plan

## Phases
1. **B**lueprint (Vision & Logic)
2. **L**ink (Connectivity)
3. **A**rchitect (The 3-Layer Build)
4. **S**tylize (Refinement & UI)
5. **T**rigger (Deployment)

## Proposed Changes

### Layer 1: Architecture (SOPs)
- [NEW] `architecture/data_collection.md` (Done)
- [NEW] `architecture/analysis.md` (Done)
- [NEW] `architecture/delivery.md` (Done)

### Layer 3: Tools (The Engines)
- [NEW] `tools/fetch_busyness.py`
    - Implements logic from `data_collection.md`.
    - Function: `get_live_busyness(target_list)`.
- [NEW] `tools/fetch_alerts.py`
    - Implements logic from `data_collection.md`.
    - Function: `get_red_alerts()`.
- [NEW] `tools/analyze_risk.py`
    - Implements logic from `analysis.md`.
    - Function: `calculate_index(busyness_data, alerts_data)`.
- [NEW] `tools/build_payload.py`
    - Implements logic from `delivery.md`.
    - Function: `construct_payload(analysis_result)`.

### Layer 2: Navigation (The Brain)
- [NEW] `main.py`
    - Orchestrates the flow: Fetch -> Analyze -> Build -> Deliver.
    - Handles exceptions and logging.

### Phase 4: Stylize (Frontend)
- [NEW] `architecture/frontend.md` (Done)
- [NEW] `dashboard/` (Vite + React + Tailwind)
    - `dashboard/src/components/Header.jsx`
    - `dashboard/src/components/LocationCard.jsx`
    - `dashboard/src/components/IntelFeed.jsx`
    - `dashboard/src/App.jsx` (Main Layout)
- [MODIFY] `main.py`
    - Update to save `payload.json` to `dashboard/public/payload.json` for easy dev access.

## Verification Plan
### Automated Tests
- **Unit Tests:** Create `tests/test_tools.py` using `pytest`.
    - Test `analyze_risk` with mock data (high variance = index increase).
    - Test `build_payload` checks schema compliance.
- **Integration Test:** Run `main.py` and verify `final_payload.json` is generated and valid.
### Manual Verification
- **UI Check:** Verify "Cyber Intel" aesthetic, animations, and data rendering in Browser.
