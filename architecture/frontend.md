# SOP: Frontend (DOUGH-UI-01)

## Goal
Visualize the "Hakirya Pizza Index" in a high-fidelity "Cyber Intel" dashboard.

## Aesthetic Rules ("Cyber Intel")
- **Theme:** Dark Mode Only.
- **Palette:**
    - Background: Deep Navy/Black (`#0a0a12`, `#12121f`).
    - Accents: Neon Cyan (`#00f0ff`), Warning Amber (`#ffcc00`), Critical Red (`#ff003c`).
    - Text: Monospace (e.g., `JetBrains Mono`, `Roboto Mono`, or `Courier New`).
- **Visual Elements:**
    - Scanlines/Grid backgrounds.
    - Blinking cursors.
    - Borders with corner accents.
    - "Hud" style layout.

## Data Integration
- **Source:** `payload.json` (fetched from `public/` or local import).
- **Refresh:** Poll every 60 seconds or auto-reload.

## Component Structure
1.  **Header:** System Status, Clock, "DEFCON" style big counter.
2.  **IntelFeed:** Scrolling list of alerts (Typewriter effect).
3.  **Grid:** Cards for each Tracker Location.
    - Live Busyness Bar (Progress bar).
    - Status/Outlier indicator.
    - Sparkline (SVG) of historical vs live (if possible).
4.  **Footer:** System meta, versions, latency.

## Tech Stack
- React (Vite)
- Tailwind CSS
- Lucide React (Icons)
