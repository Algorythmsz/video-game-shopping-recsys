"""Measure how fast a deployed API answers. For the speed and cost note in week 4.

Run: python scripts/time_requests.py https://your-service.run.app/recommendations/SAMPLEUSER0000
Wait 20 minutes without requests first, and the first number shows a start from zero.
It sends one request after another. It does not show how the service behaves under load.
"""

import argparse
import statistics
import time
import urllib.request


def seconds(url: str) -> float:
    started = time.perf_counter()
    with urllib.request.urlopen(url, timeout=60) as response:
        response.read()
    return time.perf_counter() - started


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url")
    parser.add_argument("--n", type=int, default=100, help="number of requests after the first one, at least 2")
    args = parser.parse_args()
    first = seconds(args.url)
    times = [seconds(args.url) for _ in range(args.n)]
    print(f"First request: {first * 1000:.0f} ms")
    print(f"Next {args.n}: median {statistics.median(times) * 1000:.0f} ms, p95 {statistics.quantiles(times, n=20)[-1] * 1000:.0f} ms")
    print("The time includes the network between you and the server. Write down where you measured.")


if __name__ == "__main__":
    main()
