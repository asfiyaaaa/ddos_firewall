"""Quick DDoS attack test - sends rapid requests to test rate limiting."""
import requests
import time

BASE_URL = "http://localhost:8000"

print("="*60)
print("Quick DDoS Attack Test")
print("="*60)
print(f"Target: {BASE_URL}")
print("Sending 70 rapid requests to test rate limiting...")
print("="*60)

allowed = 0
blocked = 0

for i in range(70):
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=2)
        if response.status_code == 200:
            allowed += 1
        elif response.status_code == 429:
            blocked += 1
            if blocked == 1:
                print(f"\n[BLOCKED] First block detected at request #{i+1}")
    except:
        pass
    
    if (i + 1) % 10 == 0:
        print(f"Progress: {i+1}/70 | Allowed: {allowed} | Blocked: {blocked}")
    
    time.sleep(0.1)

print("\n" + "="*60)
print("Test Results:")
print(f"  Allowed: {allowed}")
print(f"  Blocked: {blocked}")
print("="*60)

# Check stats
try:
    response = requests.get(f"{BASE_URL}/api/monitoring/stats", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"\nMonitoring Stats:")
        print(f"  Total Requests (24h): {data.get('total_requests_24h', 0)}")
        print(f"  Blocked Requests (24h): {data.get('blocked_requests_24h', 0)}")
        print(f"  Active Blocked IPs: {data.get('active_blocked_ips', 0)}")
except:
    pass

print("\nCheck the dashboard at: http://localhost:8000")



