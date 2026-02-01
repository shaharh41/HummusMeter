
import pytest
from tools.analyze_risk import calculate_index
from tools.build_payload import construct_payload

# Mock Data
MOCK_LOCATIONS_NORMAL = [
    {
        "id": "loc1",
        "name": "Pizza Normal",
        "live_data": {
            "current_busyness_percent": 30,
            "popular_times": [{"name": "Monday", "data": [10, 10, 10, 30, 30] + [30]*19 }] # Simplified
        }
    }
]

MOCK_LOCATIONS_HIGH = [
    {
        "id": "loc1",
        "name": "Pizza High",
        "live_data": {
            "current_busyness_percent": 80, # 50 diff from 30
            "popular_times": [{"name": "Monday", "data": [10, 10, 10, 30, 30] + [30]*19 }] 
        }
    }
    # Need to simulate time mocking or pass time to function to make this deterministic
    # The analyze_risk function uses datetime.now(). We should probably refactor it to accept time, 
    # but for this test we'll rely on the logic that finds *some* day. 
    # Actually, analyze_risk needs 'popular_times' to match the current day. 
    # WE will write a test that mocks the function internals or provides data for ALL days to be safe.
]

# Better Mock: Provide data for all days so datetime.now() always hits something
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
FULL_WEEK_DATA = [{"name": day, "data": [30]*24} for day in DAYS]

MOCK_LOCATIONS_ROBUST_NORMAL = [
    {
        "id": "loc1", "name": "Test Place",
        "live_data": {"current_busyness_percent": 30, "popular_times": FULL_WEEK_DATA}
    }
]

MOCK_LOCATIONS_ROBUST_HIGH = [
    {
        "id": "loc1", "name": "Test Place",
        "live_data": {"current_busyness_percent": 80, "popular_times": FULL_WEEK_DATA}
    }
]

def test_analyze_risk_normal():
    # 30 vs 30 -> Diff 0 -> OutlierScore 0 -> Level 1 (assuming 0 anomalies)
    stats, enriched = calculate_index(MOCK_LOCATIONS_ROBUST_NORMAL, [])
    assert stats['index_level'] == 1
    assert stats['anomalies_detected'] == 0
    assert enriched[0]['live_data']['is_outlier'] == False

def test_analyze_risk_high_anomaly():
    # 80 vs 30 -> Diff 50. 50/15 = 3.33 -> Outlier.
    # 1 Anomaly -> Level 2 (GUARDED)
    stats, enriched = calculate_index(MOCK_LOCATIONS_ROBUST_HIGH, [])
    assert stats['index_level'] == 2 # 1 anomaly
    assert stats['anomalies_detected'] == 1
    assert enriched[0]['live_data']['is_outlier'] == True

def test_analyze_risk_critical_alert():
    # Critical Alert -> Level 4 minimum
    alerts = [{"urgency": "critical", "content": "Test"}]
    stats, _ = calculate_index(MOCK_LOCATIONS_ROBUST_NORMAL, alerts)
    assert stats['index_level'] >= 4

def test_payload_structure():
    stats = {"index_level": 1, "label": "TEST"}
    payload = construct_payload(stats, [], [])
    assert "system_status" in payload
    assert "meta" in payload
    assert payload['meta']['version'] == "1.0.0"
