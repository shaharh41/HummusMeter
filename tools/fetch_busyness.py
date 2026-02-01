
import livepopulartimes
import time
import json
import random

def get_live_busyness(targets):
    """
    Fetches live busyness data for a list of target locations.
    Args:
        targets (list): List of dicts with 'address' or 'search_query'.
    Returns:
        list: Enriched target list with 'live_data'.
    """
    results = []
    
    print(f"[*] Fetching busyness data for {len(targets)} locations...")
    
    for target in targets:
        print(f"   > Checking: {target['name']}...")
        try:
            # Using get_populartimes_by_address as verified in handshake
            # Need to handle potential errors gracefully
            data = livepopulartimes.get_populartimes_by_address(target['address'])
            
            if data:
                current_popularity = data.get('current_popularity')
                # If current_popularity is None (sometimes happens if data is missing), default to 0
                if current_popularity is None:
                    current_popularity = 0
                    
                # Get historical data for normalization if available
                # populartimes is a list of days, each with 'data' (hours)
                popular_times = data.get('populartimes', [])
                
                live_data = {
                    "current_busyness_percent": current_popularity,
                    "popular_times": popular_times, 
                    "status": "active"
                }
            else:
                print(f"   [-] No data found for {target['name']}")
                live_data = {
                    "current_busyness_percent": 0,
                    "popular_times": [],
                    "status": "no_data"
                }
                
        except Exception as e:
            print(f"   [-] Error fetching {target['name']}: {e}")
            live_data = {
                "current_busyness_percent": 0,
                "popular_times": [],
                "status": "error"
            }
            
        # Enrich target object
        target_result = target.copy()
        target_result['live_data'] = live_data
        results.append(target_result)
        
        # Sleep to avoid rate limits (SOP: 2 seconds)
        time.sleep(2)
        
    return results

if __name__ == "__main__":
    # Test run
    with open("config.json", "r") as f:
        config = json.load(f)
    
    data = get_live_busyness(config['targets'])
    print(json.dumps(data, indent=2))
