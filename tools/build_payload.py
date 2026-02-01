
import json
import datetime

def construct_payload(system_status, tracked_locations, intel_feed):
    """
    Constructs the final JSON payload.
    Args:
        system_status (dict): Status object.
        tracked_locations (list): Enriched locations.
        intel_feed (list): Alert feed.
    Returns:
        dict: Final payload object.
    """
    payload = {
        "meta": {
            "version": "1.0.0",
            "generated_at": datetime.datetime.now().isoformat(),
            "system": "System Pilot // B.L.A.S.T."
        },
        "system_status": system_status,
        "tracked_locations": tracked_locations,
        "intel_feed": intel_feed
    }
    
    return payload

if __name__ == "__main__":
    # Test
    print(json.dumps(construct_payload({}, [], []), indent=2))
