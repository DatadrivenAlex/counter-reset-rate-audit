'Calculate counter deltas and rates without hiding resets or unusually long sample gaps.'

from math import isfinite


def analyze(data):
    points = data["samples"]
    limit = data["max_gap_seconds"]
    if not isfinite(limit) or limit <= 0:
        raise ValueError("max_gap_seconds must be positive")
    for t, value in points:
        if not isfinite(t) or type(value) is not int or value < 0:
            raise ValueError("invalid sample")
    result = []
    for (t0, a), (t1, b) in zip(points, points[1:]):
        elapsed = t1 - t0
        if elapsed <= 0 or not isfinite(elapsed):
            raise ValueError("timestamps must be strictly increasing with finite intervals")
        reset, gap = b < a, elapsed > limit
        delta = b if reset else b - a
        result.append({"start": t0, "end": t1, "increase_lower_bound": delta,
                       "reset": reset, "gap": gap, "rate": None if reset or gap else delta / elapsed})
    return result


import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input file")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(analyze(payload), indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
