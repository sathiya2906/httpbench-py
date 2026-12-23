# httpbench-py

A zero-dependency **Python** HTTP/1.1 latency profiler computing `min`, `p50`, `p95`, `p99`, and `max` tail-latency percentiles alongside error counts, verified against deterministic local loopback servers.

## Problem & Motivation
Simple average latency hides severe tail spikes experienced by real users. `httpbench-py` reports exact percentile distributions with zero third-party packages required.

## Profiling Flowchart
```mermaid
flowchart TD
  A["Target URL & Request Count"] --> B["Loop Requests via urllib"]
  B --> C["Measure Wall Time with time.perf_counter()"]
  C -->|HTTP 2xx/3xx| D["Append Latency (ms) Sample"]
  C -->|Error / Timeout| E["Increment errors Counter"]
  D --> F["Sort Samples & Compute p50 / p95 / p99"]
  E --> G["Return Summary Dictionary"]
  F --> G
```

## Run & Test
```bash
python -m pytest -v
```

## License
MIT License — Copyright (c) 2026 Sathiyapriya S.
