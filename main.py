
import json
import sys
import os
import time
from tools.fetch_busyness import get_live_busyness
from tools.fetch_alerts import get_red_alerts
from tools.analyze_risk import calculate_index
from tools.build_payload import construct_payload

def load_config(path="config.json"):
    with open(path, "r") as f:
        return json.load(f)

def save_payload(payload):
    # Determine path
    # Prod: dashboard/public/payload.json
    # Dev: .tmp/final_payload.json (Backup)
    
    paths = [
        os.path.join(".tmp", "final_payload.json"),
        os.path.join("dashboard", "public", "payload.json")
    ]
    
    if not os.path.exists(".tmp"):
        os.makedirs(".tmp")
        
    for path in paths:
        try:
            # Ensure dir exists
            directory = os.path.dirname(path)
            if not os.path.exists(directory):
                os.makedirs(directory)
                
            with open(path, "w") as f:
                json.dump(payload, f, indent=2)
            print(f"[+] Payload saved to {path}")
        except Exception as e:
            print(f"[-] Warning: Could not save to {path}: {e}")

def run_pipeline():
    print("====================================")
    print(" SYSTEM PILOT // B.L.A.S.T. ORBIT ")
    print("====================================")
    
    # 1. Load Config
    try:
        config = load_config()
        targets = config.get('targets', [])
        alert_endpoint = config.get('api', {}).get('red_alert_endpoint')
    except Exception as e:
        print(f"[-] Critical: Failed to load config. {e}")
        return False

    # 2. Fetch Data (Parallelizable, but sequential for now)
    busyness_data = get_live_busyness(targets)
    alerts_data = get_red_alerts(alert_endpoint)
    
    # 3. Analyze
    system_status, enriched_locations = calculate_index(busyness_data, alerts_data)
    
    # 4. Construct Payload
    payload = construct_payload(system_status, enriched_locations, alerts_data)
    
    # 5. Deliver (Save to local for now)
    save_payload(payload)
    
    print("====================================")
    print(f" RESULT: {system_status['label']} (Level {system_status['index_level']})")
    print("====================================")
    
    return True

if __name__ == "__main__":
    success = run_pipeline()
    sys.exit(0 if success else 1)
