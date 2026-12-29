# Exercise 1-4. Docker and a deployment check (about 4 hours)

**What you write:** `check_service` in `src/gamerec/smoke.py`  
**What it needs first:** Nothing for the function. Running the container needs exercise 3.  
**Check:** `pytest tests/test_smoke.py`

## Why a check is needed

A deployment can fail even when every unit test passes. The recommendation file may be missing from the image, the port may be wrong, or public access may be blocked. So right after deploying, a short check calls the real URL. This is called a smoke test.

`check_service` receives the function that sends requests as an argument. That lets you pass in fake responses in tests and real HTTP after deployment.

## Options

| | Good | Bad |
|---|---|---|
| Copy the code to a server | Quick once | "It works on my computer", and nobody can repeat it |
| **Docker image** | The same package runs on your laptop, Cloud Run and Kubernetes | You must learn to keep it small and safe |
| Buildpacks (Cloud Run builds from source) | No Dockerfile | You see less of what happens, and it is harder to run locally |

**Why Docker?** One image serves two targets in this week, so you can compare them.

## Steps

1. Write `check_service`. (1 hour 30 minutes)
2. Read `deploy/Dockerfile` line by line. It is already complete. (30 minutes)
3. Build the image, run it, and check it. (1 hour)

   ```bash
   docker build -f deploy/Dockerfile -t game-recs .
   docker run --rm -p 8080:8080 game-recs
   # in another terminal
   python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
   ```

4. Break it on purpose. Make each change below, note whether the check catches it, then undo it. (1 hour)
   - Change `--host 0.0.0.0` to `127.0.0.1`.
   - Move `RUN pip install` after `COPY artifacts/...`, change only the recommendation file, and rebuild. What gets slower?
   - Remove `exec` and measure how long `docker stop` takes.

## Hints (one at a time, when stuck)

1. Both users need the same work. A loop over two `(user_id, expected source)` pairs keeps it short.
2. Too few items and duplicates can share one condition. Don't report the same cause twice for one response.

## Interview questions

- If the server listens on `127.0.0.1`, why can't you connect from outside the container?
- Why are numpy and pandas not in the image?
- What are the pros and cons of putting the recommendation file inside the image?
