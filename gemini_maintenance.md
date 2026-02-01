# Maintenance Log & Procedures

## Operational Procedures

### 1. Daily Health Check
- Verify `payload.json` timestamp is current (dashboard footer).
- Check `LivePopularTimes` for consistently "Closed" or "0" values (indicates possible IP ban or HTML change).
- **Fix:** If Google scraping fails, update `livepopulartimes` library or rotate IP (use VPN/Proxy).

### 2. API Key Rotation
- **Red Alert API:** If endpoint `api.tzevaadom.co.il` changes, update `config.json`.
- **Google Maps:** Currently using no-key scraping. If switching to Official Place API, add `GOOGLE_API_KEY` to `.env` and `tools/fetch_busyness.py`.

### 3. Adding Locations
- Edit `config.json` -> `targets`.
- Add new object with `id`, `name`, `address`.
- **Note:** Restart `scheduler.py` to ingest new config.

## Known Issues / Troubleshooting
- **Issue:** Dashboard shows "SYSTEM ERROR".
    - **Cause:** `payload.json` missing or corrupt.
    - **Fix:** Run `python main.py` manually to regenerate.
- **Issue:** All locations show "0%".
    - **Cause:** Late night (everything closed) or Google Scrape failure.
    - **Fix:** Check `tools/handshake_google.py`.

## Changelog
- **v1.0.0 (Initial Launch):**
    - 6 Targets (Tel Aviv).
    - Red Alert Integration.
    - React Dashboard (Dark/Neon).
