# Deployment Guide (Cloud Transfer)

## Architecture Overview
The system consists of two parts:
1.  **Backend (Python Worker):** Runs `main.py` periodically (Cron/Scheduler) to generate `payload.json`.
2.  **Frontend (Static Web App):** React app served via CDN (Vercel/Netlify), consuming `payload.json`.

## Strategy: "Decoupled Handoff"
The backend writes to a shared storage or Git repo, the frontend reads from it.

### Option A: Vercel (Recommmended for Static)
1.  **Frontend:**
    - Connect `dashboard/` to Vercel.
    - Build Command: `npm run build`
    - Output Directory: `dist`
2.  **Backend:**
    - Can be run on a cheap VPS (DigitalOcean/Hetzner) or a GitHub Action "CRON".
    - **GitHub Action Approach:**
        - Workflow runs every 5 mins.
        - Runs `main.py`.
        - Commits `payload.json` back to the repo (triggers Vercel rebuild or just raw GitHub content access).
        - *Warning:* Committing data frequently pollutes git history. Better to upload to S3/Firebase Storage.

### Option B: VPS (All-in-One)
1.  Provision Ubuntu VPS.
2.  Clone Repo.
3.  **Backend:**
    - Install Python 3.x + `pip install -r requirements.txt`.
    - Setup `systemd` service for `scheduler.py`.
4.  **Frontend:**
    - `npm run build`.
    - Serve `dashboard/dist` via Nginx.
    - Nginx also serves `payload.json` (symlinked from `.tmp/` or written directly to `dist/`).

## Environment Variables
Ensure the production environment has:
- `PYTHONUNBUFFERED=1`
- Any future API keys (Telegram/Google) in `.env`.

## Triggers
- **Local:** `python tools/scheduler.py`
- **Cloud:** Cron `*/1 * * * * python /app/main.py`
