"""Summarise an HTTP access log.

Each line looks like:
    2026-12-20T10:00:01 GET /api/orders 200 123ms

summarize(path) returns one row per URL path, busiest path first:
    {"path": str, "count": int, "error_rate": float, "p95_ms": int}

- An error is any 5xx response (500-599).
- p95 uses the nearest-rank method: the value at position ceil(0.95 * n)
  in the sorted list (1-based).
"""
import sys


def parse_line(line):
    ts, method, path, status, duration = line.split()
    return {
        "method": method,
        "path": path,
        "status": int(status),
        "ms": int(duration.strip("ms")),
    }


def summarize(path):
    f = open(path)
    stats = {}
    for line in f:
        if not line:
            continue
        rec = parse_line(line)
        key = rec["path"]
        if key not in stats:
            stats[key] = {"count": 0, "errors": 0, "durations": []}
        stats[key]["count"] += 1
        if rec["status"] > 500:
            stats[key]["errors"] += 1
        stats[key]["durations"].append(rec["ms"])

    result = []
    for key, s in stats.items():
        durations = sorted(s["durations"])
        p95 = durations[int(len(durations) * 0.95)]
        result.append({
            "path": key,
            "count": s["count"],
            "error_rate": s["errors"] / s["count"],
            "p95_ms": p95,
        })
    return sorted(result, key=lambda r: r["count"])


if __name__ == "__main__":
    for row in summarize(sys.argv[1]):
        print(row)
