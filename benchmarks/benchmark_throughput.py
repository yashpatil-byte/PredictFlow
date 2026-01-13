"""
Throughput benchmark for PredictFlow API.
"""

import requests
import time
import concurrent.futures
from typing import List

API_URL = "http://localhost:8000/predict"


def make_prediction():
    """Make a single prediction request."""
    payload = {
        "user_id": "test_user",
        "features": {
            "age": 25,
            "purchase_history": 5,
            "session_duration": 1200
        }
    }
    
    start = time.time()
    try:
        response = requests.post(API_URL, json=payload, timeout=5)
        latency = (time.time() - start) * 1000
        return {
            "success": response.status_code == 200,
            "latency_ms": latency
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "latency_ms": (time.time() - start) * 1000
        }


def benchmark_throughput(duration_seconds: int = 60, num_threads: int = 10):
    """
    Benchmark API throughput.
    
    Args:
        duration_seconds: Duration of benchmark
        num_threads: Number of concurrent threads
    """
    print(f"🚀 Starting throughput benchmark...")
    print(f"   Duration: {duration_seconds}s")
    print(f"   Threads: {num_threads}")
    print()
    
    results = []
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
        futures = []
        
        while time.time() - start_time < duration_seconds:
            future = executor.submit(make_prediction)
            futures.append(future)
            
            # Limit queue size
            if len(futures) > 1000:
                futures = [f for f in futures if not f.done()]
        
        # Collect results
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            results.append(result)
    
    # Calculate statistics
    total_requests = len(results)
    successful = sum(1 for r in results if r.get("success", False))
    latencies = [r["latency_ms"] for r in results if r.get("success", False)]
    
    if latencies:
        avg_latency = sum(latencies) / len(latencies)
        p50 = sorted(latencies)[len(latencies) // 2]
        p95 = sorted(latencies)[int(len(latencies) * 0.95)]
        p99 = sorted(latencies)[int(len(latencies) * 0.99)]
    else:
        avg_latency = p50 = p95 = p99 = 0
    
    throughput = successful / duration_seconds
    
    print("📊 Results:")
    print(f"   Total Requests: {total_requests}")
    print(f"   Successful: {successful} ({successful/total_requests*100:.1f}%)")
    print(f"   Throughput: {throughput:.0f} requests/sec")
    print(f"   Avg Latency: {avg_latency:.2f}ms")
    print(f"   P50 Latency: {p50:.2f}ms")
    print(f"   P95 Latency: {p95:.2f}ms")
    print(f"   P99 Latency: {p99:.2f}ms")


if __name__ == "__main__":
    benchmark_throughput(duration_seconds=60, num_threads=20)

