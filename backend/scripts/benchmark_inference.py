"""
EcoSort AI - Real Inference Latency Benchmark Script (Week 6 - Member A)
Measures actual YOLOv8n (best.pt) inference latency on the host hardware.
Usage:
    python backend/scripts/benchmark_inference.py
"""

import platform
import statistics
import sys
import time
from pathlib import Path

import cv2
import numpy as np

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from services.ai_service import get_model


def main():
    model = get_model()
    if model is None:
        print("ERROR: Could not load YOLOv8 model.")
        sys.exit(1)

    sample_dir = BACKEND_DIR.parent / "frontend" / "public" / "samples"
    sample_paths = sorted(sample_dir.glob("*.jpg"))
    if sample_paths:
        images = [cv2.imread(str(p)) for p in sample_paths]
        images = [img for img in images if img is not None]
    else:
        images = [np.zeros((640, 640, 3), dtype=np.uint8)]

    # Warm-up 2 iterations
    for _ in range(2):
        model.predict(images[0], conf=0.5, verbose=False)

    latencies_ms = []
    iterations = 12
    for i in range(iterations):
        img = images[i % len(images)]
        t0 = time.perf_counter()
        model.predict(img, conf=0.5, verbose=False)
        latencies_ms.append((time.perf_counter() - t0) * 1000.0)

    latencies_sorted = sorted(latencies_ms)
    mean_ms = statistics.mean(latencies_sorted)
    p50_ms = statistics.median(latencies_sorted)
    p95_idx = min(len(latencies_sorted) - 1, int(0.95 * len(latencies_sorted)))
    p95_ms = latencies_sorted[p95_idx]

    print("=" * 60)
    print("  EcoSort AI - Real YOLOv8n (best.pt) Benchmark Results")
    print("=" * 60)
    print(f"Platform       : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python         : {platform.python_version()}")
    print(f"Model Classes  : {len(model.names)}")
    print(f"Iterations     : {iterations} (after 2 warm-up runs)")
    print(f"Min Latency    : {min(latencies_sorted):.2f} ms")
    print(f"Median (P50)   : {p50_ms:.2f} ms")
    print(f"Mean Latency   : {mean_ms:.2f} ms")
    print(f"P95 Latency    : {p95_ms:.2f} ms")
    print(f"Max Latency    : {max(latencies_sorted):.2f} ms")
    print("=" * 60)


if __name__ == "__main__":
    main()
