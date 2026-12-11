# Counter Reset Rate Audit

Calculate counter deltas and rates without hiding resets or unusually long sample gaps.

Input: `samples` pairs of `[timestamp_seconds, nonnegative_counter]` in strictly increasing time order and `max_gap_seconds`. A drop marks a reset; the post-reset counter is a lower bound on the increase and its rate is left null. Long gaps are also marked and their rate is omitted. This demo does not interpolate, infer wraparound or reconstruct missing events.

## Run locally

Python 3.11+; no third-party dependencies.

```sh
python demo.py example.json
python -m unittest discover -v
```

`example.json` contains synthetic input for the demo.
