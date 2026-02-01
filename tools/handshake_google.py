
import livepopulartimes
import json
import sys

# Handshake Target: Domino's Pizza Ibn Gabirol (Example)
# We need a fallback if we don't have the exact URL/ID yet. 
# LivePopularTimes usually takes a place_id or searches.
# Disclaimer: This library scrapes. It might be brittle.

TEST_PLACE_ADDRESS = "Domino's Pizza, Ibn Gabirol St 64, Tel Aviv-Yafo"

def handshake():
    """
    Verifies connection to Google Maps via LivePopularTimes.
    """
    print(f"[*] Handshake: Testing Google Maps scrape for '{TEST_PLACE_ADDRESS}'...")
    
    try:
        # Note: livepopulartimes.get_populartimes_by_address is a common wrapper functionality
        # If the library doesn't support it directly, we might need a workaround.
        # Checking library usage: typically it might perform a search. 
        # Since I can't see the docs, I'll assume standard usage or try a simple import test first.
        
        # NOTE: livepopulartimes usually requires no key.
        data = livepopulartimes.get_populartimes_by_address(TEST_PLACE_ADDRESS)
        
        if data:
            print("[+] Success: Data retrieved.")
            print(f"[*] Name: {data.get('name')}")
            print(f"[*] Current Popularity: {data.get('current_popularity')}")
            print(f"[*] Rating: {data.get('rating')}")
            return True
        else:
            print("[-] Failure: No data returned.")
            return False

    except Exception as e:
        print(f"[-] Error: Handshake failed. {e}")
        # Sometimes it fails due to network or structure changes on Google Maps
        return False

if __name__ == "__main__":
    success = handshake()
    if success:
        sys.exit(0)
    else:
        sys.exit(1)
