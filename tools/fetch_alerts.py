
import requests
import json

def get_red_alerts(endpoint="https://api.tzevaadom.co.il/notifications"):
    """
    Polles the Red Alert API for recent alerts.
    Args:
        endpoint (str): API URL.
    Returns:
        list: List of relevant alert objects.
    """
    print(f"[*] connecting to Red Alert API: {endpoint}...")
    intel_feed = []
    
    try:
        response = requests.get(endpoint, timeout=10)
        
        if response.status_code == 200:
            try:
                data = response.json()
                # Determine data structure (list or dict)
                alerts = []
                if isinstance(data, list):
                    alerts = data
                elif isinstance(data, dict):
                    # Sometimes APIs return a wrapper dict
                    if 'alerts' in data:
                        alerts = data['alerts']
                    else:
                        # Fallback for some endpoints that return a single object or different keys
                        alerts = [data] if data else []
                
                # Filter/Parse Logic (SOP: Filter for Tel Aviv / Gush Dan / Major)
                # For now, we ingest everything but mark urgency based on location
                for alert in alerts:
                    # Defensive coding: check keys exist
                    location = alert.get('cities', []) # Often a list of cities
                    if isinstance(location, list):
                        location_str = ", ".join(location)
                    else:
                        location_str = str(location)
                        
                    description = alert.get('description', 'Red Alert')
                    
                    # Logic to determine urgency
                    urgency = "low"
                    if "Tel Aviv" in location_str or "Gush Dan" in location_str:
                        urgency = "critical"
                    elif "Nationwide" in location_str:
                        urgency = "high"
                    
                    intel_item = {
                        "source": "Red Alert",
                        "content": f"{description}: {location_str}",
                        "timestamp": alert.get('time', ''),
                        "urgency": urgency
                    }
                    intel_feed.append(intel_item)
                    
            except json.JSONDecodeError:
                print("[-] Error decoding JSON from Red Alert API")
        else:
            print(f"[-] API Error: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"[-] Connection Error: {e}")
        
    return intel_feed

if __name__ == "__main__":
    feed = get_red_alerts()
    print(json.dumps(feed, indent=2))
