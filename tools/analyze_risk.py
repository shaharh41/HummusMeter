
import datetime

def calculate_index(tracked_locations, intel_feed):
    """
    Analyzes data to determine the Index Level and enrich locations.
    Args:
        tracked_locations (list): List of location dicts with 'live_data'.
        intel_feed (list): List of alert dicts.
    Returns:
        tuple: (system_status, enriched_locations)
    """
    print("[*] Analyzing Risk Factors...")
    
    current_time = datetime.datetime.now()
    current_weekday = current_time.weekday() # 0=Monday, 6=Sunday
    current_hour = current_time.hour
    
    anomalies_count = 0
    enriched_locations = []
    
    # 1. Analyze Busyness (The Hakirya Rule)
    for loc in tracked_locations:
        live_data = loc.get('live_data', {})
        current_pop = live_data.get('current_busyness_percent', 0)
        
        # Get historical average for this hour
        normal_pop = 0
        popular_times = live_data.get('popular_times', [])
        
        # livepopulartimes format: list of 7 days, each has 'name' and 'data' (24 ints)
        # Google weeks usually start Monday (0) or Sunday. livepopulartimes maps to ISO weekdays (0=Mon) usually.
        # Let's try to match safely.
        
        try:
            # Finding the matching day
            # Assuming popular_times is ordered Mon-Sun or we check 'name'
            # livepopulartimes usually returns: [{'name': 'Monday', 'data': [...]}, ...]
            
            day_map = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            today_name = day_map[current_weekday]
            
            day_data = next((d for d in popular_times if d['name'] == today_name), None)
            
            if day_data:
                # 'data' is array of 24 ints
                hours_data = day_data.get('data', [])
                if 0 <= current_hour < len(hours_data):
                    normal_pop = hours_data[current_hour]
        except Exception as e:
            print(f"[-] Error parsing historical data for {loc.get('name')}: {e}")
        
        # Calculate Outlier Score
        # Logic: (Live - Historical) / 15
        # 15 is the approximation of 1 standard deviation in this context
        
        if normal_pop < 1: normal_pop = 1 # Avoid div/0 or weirdness, though we subtract
        
        diff = current_pop - normal_pop
        
        # Only count positive spikes
        if diff > 0:
            outlier_score = diff / 15.0
        else:
            outlier_score = 0
            
        is_outlier = outlier_score >= 1.0
        
        if is_outlier:
            anomalies_count += 1
            
        # Enrich Live Data
        live_data['normal_busyness_percent'] = normal_pop
        live_data['is_outlier'] = is_outlier
        live_data['outlier_score'] = round(outlier_score, 2)
        
        loc['live_data'] = live_data
        enriched_locations.append(loc)

    # 2. Analyze Alerts
    major_alert = False
    critical_alert = False
    
    for item in intel_feed:
        urgency = item.get('urgency', 'low')
        if urgency == 'high':
            major_alert = True
        elif urgency == 'critical':
            critical_alert = True
            
    # 3. Determine Index Level
    # Level 1 (LOW): 0 anomalies.
    # Level 2 (GUARDED): 1-2 anomalies.
    # Level 3 (ELEVATED): 3-4 anomalies.
    # Level 4 (HIGH): 5-6 anomalies OR 1 Major/Critical Alert.
    # Level 5 (CRITICAL): Critical Alert AND 4+ Anomalies.
    
    index_level = 1
    label = "DOUGHCON 5 - NORMAL"
    
    if critical_alert and anomalies_count >= 4:
        index_level = 5
        label = "DOUGHCON 1 - CRITICAL THREAT"
    elif anomalies_count >= 5 or critical_alert or major_alert:
        index_level = 4
        label = "DOUGHCON 2 - HIGH ALERT"
    elif anomalies_count >= 3:
        index_level = 3
        label = "DOUGHCON 3 - ELEVATED"
    elif anomalies_count >= 1:
        index_level = 2
        label = "DOUGHCON 4 - INCREASED WATCH"
    else:
        index_level = 1
        label = "DOUGHCON 5 - NORMAL"

    system_status = {
        "index_level": index_level,
        "label": label,
        "is_escalated": index_level >= 3,
        "anomalies_detected": anomalies_count,
        "active_alerts": len(intel_feed)
    }
    
    return system_status, enriched_locations
