"""Test script to simulate DDoS attacks on the DDoS Firewall."""
import requests
import time
import threading
from concurrent.futures import ThreadPoolExecutor
import random

# Server URL
BASE_URL = "http://localhost:8000"

def send_request(endpoint="/health", delay=0):
    """Send a single HTTP request."""
    try:
        response = requests.get(f"{BASE_URL}{endpoint}", timeout=5)
        return {
            "status_code": response.status_code,
            "success": response.status_code == 200,
            "blocked": response.status_code == 429
        }
    except Exception as e:
        return {"error": str(e), "success": False}

def normal_traffic_test():
    """Test normal traffic (should be allowed)."""
    print("\n" + "="*60)
    print("TEST 1: Normal Traffic (5 requests over 10 seconds)")
    print("="*60)
    
    for i in range(5):
        result = send_request("/health", delay=2)
        status = "[OK] ALLOWED" if result.get("success") else "[BLOCKED]" if result.get("blocked") else "[ERROR]"
        print(f"Request {i+1}: {status} (Status: {result.get('status_code', 'N/A')})")
        time.sleep(2)

def rapid_requests_test():
    """Test rapid requests (should trigger rate limiting)."""
    print("\n" + "="*60)
    print("TEST 2: Rapid Requests (70 requests in 10 seconds)")
    print("Expected: Should be blocked after ~60 requests")
    print("="*60)
    
    allowed = 0
    blocked = 0
    errors = 0
    
    for i in range(70):
        result = send_request("/health")
        
        if result.get("success"):
            allowed += 1
        elif result.get("blocked"):
            blocked += 1
            if blocked == 1:
                print(f"\n[BLOCKED] FIRST BLOCK at request #{i+1}")
        else:
            errors += 1
        
        if (i + 1) % 10 == 0:
            print(f"Progress: {i+1}/70 requests | Allowed: {allowed} | Blocked: {blocked} | Errors: {errors}")
        
        time.sleep(0.15)  # Small delay between requests
    
    print(f"\n📊 Results: Allowed: {allowed} | Blocked: {blocked} | Errors: {errors}")

def concurrent_requests_test():
    """Test concurrent requests from multiple threads."""
    print("\n" + "="*60)
    print("TEST 3: Concurrent Requests (20 threads, 5 requests each)")
    print("="*60)
    
    def worker(thread_id):
        results = []
        for i in range(5):
            result = send_request("/health")
            results.append(result)
            time.sleep(0.5)
        return results
    
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [executor.submit(worker, i) for i in range(20)]
        all_results = []
        for future in futures:
            all_results.extend(future.result())
    
    allowed = sum(1 for r in all_results if r.get("success"))
    blocked = sum(1 for r in all_results if r.get("blocked"))
    errors = sum(1 for r in all_results if not r.get("success") and not r.get("blocked"))
    
    print(f"📊 Results: Allowed: {allowed} | Blocked: {blocked} | Errors: {errors}")

def sustained_attack_test():
    """Test sustained attack over time."""
    print("\n" + "="*60)
    print("TEST 4: Sustained Attack (100 requests over 2 minutes)")
    print("="*60)
    
    allowed = 0
    blocked = 0
    
    for i in range(100):
        result = send_request("/health")
        
        if result.get("success"):
            allowed += 1
        elif result.get("blocked"):
            blocked += 1
        
        if (i + 1) % 20 == 0:
            print(f"Progress: {i+1}/100 | Allowed: {allowed} | Blocked: {blocked}")
        
        time.sleep(1.2)  # ~1 request per second
    
    print(f"\n📊 Final Results: Allowed: {allowed} | Blocked: {blocked}")

def check_monitoring_stats():
    """Check the monitoring API to see attack statistics."""
    print("\n" + "="*60)
    print("CHECKING MONITORING STATISTICS")
    print("="*60)
    
    try:
        response = requests.get(f"{BASE_URL}/api/monitoring/stats", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"[OK] Total Requests (24h): {data.get('total_requests_24h', 0)}")
            print(f"[BLOCKED] Blocked Requests (24h): {data.get('blocked_requests_24h', 0)}")
            print(f"[LOCKED] Active Blocked IPs: {data.get('active_blocked_ips', 0)}")
            print(f"[STATS] Block Rate: {data.get('block_rate', 0)}%")
            
            if data.get('blocked_ips'):
                print(f"\n[BLOCKED] Currently Blocked IPs:")
                for ip in data['blocked_ips'][:5]:  # Show first 5
                    print(f"   - {ip.get('ip')}: {ip.get('request_count')} requests")
        else:
            print(f"[WARNING] Could not fetch stats (Status: {response.status_code})")
    except Exception as e:
        print(f"[ERROR] Error fetching stats: {e}")

def main():
    """Run all DDoS attack tests."""
    print("\n" + "="*60)
    print("DDoS FIREWALL TEST SUITE")
    print("="*60)
    print(f"Target: {BASE_URL}")
    print(f"Testing rate limit: 60 requests/minute")
    print("="*60)
    
    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code != 200:
            print("[ERROR] Server is not responding correctly")
            return
    except Exception as e:
        print(f"[ERROR] Cannot connect to server: {e}")
        print("Make sure the FastAPI server is running on http://localhost:8000")
        return
    
    print("[OK] Server is running!\n")
    
    # Run tests
    try:
        normal_traffic_test()
        time.sleep(2)
        
        rapid_requests_test()
        time.sleep(5)
        
        check_monitoring_stats()
        time.sleep(2)
        
        concurrent_requests_test()
        time.sleep(2)
        
        check_monitoring_stats()
        
        print("\n" + "="*60)
        print("[OK] ALL TESTS COMPLETED")
        print("="*60)
        print("\n[TIPS]")
        print("   - Check the dashboard at http://localhost:8000")
        print("   - View API docs at http://localhost:8000/docs")
        print("   - Check MySQL database for logged attacks")
        
    except KeyboardInterrupt:
        print("\n\n[WARNING] Tests interrupted by user")
    except Exception as e:
        print(f"\n[ERROR] Error during testing: {e}")

if __name__ == "__main__":
    main()

