# Project Constitution

## Data Schemas
### Payload Schema
```json
{
  "system_status": {
    "index_level": 1, // 1-5
    "label": "DOUGHCON 4 - INCREASED WATCH",
    "is_escalated": false
  },
  "tracked_locations": [
    {
      "id": "pizza_sarona_01",
      "name": "Domino's Pizza - Ibn Gabirol",
      "distance_to_kirya": "0.6km",
      "live_data": {
        "current_busyness_percent": 78,
        "normal_busyness_percent": 30,
        "is_outlier": true
      }
    }
  ],
  "intel_feed": [
    {
      "source": "Red Alert",
      "content": "Sirens in Northern Israel",
      "urgency": "high"
    }
  ]
}
```

## Behavioral Rules
- **Tone:** Clinical, minimalist, "Intel-style."
- **Logic Rule:** The "Index Score" must increase only when live busyness exceeds a 1-standard-deviation threshold from the historical "Normal" for that specific hour/day.

## Source of Truth (Target List)
1. **Domino's Pizza (Ibn Gabirol)** - Primary late-night delivery hub.
2. **Tony Vespa (Rothschild)** - High-volume slice shop.
3. **Pizza Hut (London Ministore)** - Adjacent to Kirya gates.
4. **Dixie Grill Bar (Yigal Alon)** - Famous 24/7 spot; massive indicator.
5. **Benedict (Sarona)** - 24/7 "Comfort food" indicator.
6. **Golda Ice Cream (Sarona)** - Foot traffic proxy.

## Architectural Invariants
- **Layer 1:** SOPs (`architecture/`)
- **Layer 2:** Navigation
- **Layer 3:** Tools (`tools/`)
- **Golden Rule:** If logic changes, update the SOP before updating the code.

## Maintenance Log
