"""Zero-dependency HTTP/1.1 latency percentile profiler (p50/p95/p99)."""
import math
import time
import urllib.request


def percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    k = max(0, min(len(s) - 1, math.ceil((p / 100.0) * len(s)) - 1))
    return round(s[k], 3)


def summarize_latencies(samples_ms: list[float], errors: int = 0) -> dict:
    return {
        "count": len(samples_ms),
        "errors": errors,
        "min_ms": round(min(samples_ms), 3) if samples_ms else 0.0,
        "p50_ms": percentile(samples_ms, 50),
        "p95_ms": percentile(samples_ms, 95),
        "p99_ms": percentile(samples_ms, 99),
        "max_ms": round(max(samples_ms), 3) if samples_ms else 0.0,
    }


def probe(url: str, requests_count: int = 5, timeout: float = 5.0) -> dict:
    samples = []
    errors = 0
    for _ in range(requests_count):
        t0 = time.perf_counter()
        try:
            with urllib.request.urlopen(url, timeout=timeout) as resp:
                resp.read()
            samples.append((time.perf_counter() - t0) * 1000.0)
        except Exception:
            errors += 1
    return summarize_latencies(samples, errors)
