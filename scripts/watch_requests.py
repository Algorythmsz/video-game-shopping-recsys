"""Send requests without stopping and report every one that fails.

Run it in a second terminal while you stop a pod or update a version:
python scripts/watch_requests.py http://127.0.0.1:8080/recommendations/SAMPLEUSER0000 --seconds 60
"""

import argparse
import time
import urllib.error
import urllib.request


def answer(url: str) -> str:
    """'ok', or the reason why the request failed. Every call opens a new connection."""
    try:
        with urllib.request.urlopen(url, timeout=2) as response:
            response.read()
            return "ok"
    except urllib.error.HTTPError as error:
        return f"status {error.code}"
    except OSError as error:
        return str(getattr(error, "reason", error)) or type(error).__name__


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url")
    parser.add_argument("--seconds", type=float, default=60)
    parser.add_argument("--rps", type=float, default=10, help="requests per second")
    args = parser.parse_args()
    started = last_ok = time.perf_counter()
    sent = failed = 0
    longest = 0.0
    try:
        while (now := time.perf_counter()) - started < args.seconds:
            result = answer(args.url)
            sent += 1
            done = time.perf_counter()
            longest = max(longest, done - last_ok)
            if result == "ok":
                last_ok = done
            else:
                failed += 1
                print(f"{now - started:6.1f} s  {result}", flush=True)
            time.sleep(max(0.0, 1 / args.rps - (done - now)))
    except KeyboardInterrupt:
        pass
    print(f"{sent} requests, {failed} failed. Longest time without an answer: {longest:.1f} s")


if __name__ == "__main__":
    main()
