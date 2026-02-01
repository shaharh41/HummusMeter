
import requests
import json
import sys

# Tzofar Red Alert Real-time API (or equivalent public endpoint)
# We will check the official Pikeud HaOref history or a focused Red Alert API.
# Using 'tzofar' unofficial API or similar for testing.

RED_ALERT_API = "https://api.tzevaadom.co.il/notifications"

def handshake():
    """
    Verifies connection to the Red Alert API.
    Returns: Boolean (Success/Fail) and message.
    """
    print(f"[*] Handshake: Connecting to Red Alert API ({RED_ALERT_API})...")
    
    try:
        # Using a timeout to prevent hanging
        response = requests.get(RED_ALERT_API, timeout=10)
        
        if response.status_code == 200:
            print(f"[+] Success: Connected. Status Code: {response.status_code}")
            try:
                data = response.json()
                # Just show the structure of the last alert if exists
                if isinstance(data, list) and len(data) > 0:
                     print(f"[*] Latest Alert Sample: {json.dumps(data[0], ensure_ascii=False)}")
                elif isinstance(data, dict):
                     print(f"[*] Response Sample: {json.dumps(data, ensure_ascii=False)}")
                else:
                    print("[*] Valid JSON received, but structure is empty or unknown.")
                    
                return True
            except json.JSONDecodeError:
                print("[-] Error: Response was not valid JSON.")
                return False
        else:
            print(f"[-] Failure: Status Code {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"[-] Error: Connection failed. {e}")
        return False

if __name__ == "__main__":
    success = handshake()
    if success:
        sys.exit(0)
    else:
        sys.exit(1)
