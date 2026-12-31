# 1-4: Docker, and a check after deploying

*Week 4, together, about 3 hours. Code: `check_service` in [`smoke.py`](../src/gamerec/smoke.py). Tests: `python scripts/course.py check 1-4`. Running the container needs 1-3.*

All tests can pass and a deployment can still be broken: the recommendation file didn't make it into the image, the port is wrong, or external traffic isn't allowed in. So right after every deployment, we hit the real URL a few times and check the responses. This is called a smoke test.

`check_service` takes the request-sending function as an argument. In unit tests that's a fake; after a deployment it makes real HTTP calls.

Here's how the packaging options compare:

| | Good | Bad |
|---|---|---|
| Copy the code to a server | Quick, once | Works on that one server and nobody can reproduce it |
| Docker image (we do this) | The same image runs on both of our laptops, and later on Cloud Run or Kubernetes | You have to learn how to keep it small and secure |
| Buildpacks (Cloud Run builds from source) | No Dockerfile needed | Less visibility into what's inside, and harder to run locally |

We want the exact same package to run on both of our laptops and move cleanly to other environments later, so Docker it is. In [1-5](1-5_docker_compose.md), Docker Compose starts this image for us.

## What to do

Write `check_service` first (about an hour and a half). Then read [`deploy/Dockerfile`](../deploy/Dockerfile) line by line—it's already written, but you should understand what every line does. Next, build it, start it, and run the smoke test:

```bash
docker build -f deploy/Dockerfile -t game-recs .
docker run --rm -p 8080:8080 game-recs
# in another terminal
python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
```

Now break it on purpose, one change at a time, and see whether the smoke test catches it:

- Change `--host 0.0.0.0` to `127.0.0.1`.
- Move `RUN pip install` below `COPY artifacts/...`, edit only the recommendation file, and rebuild. What got slower?
- Remove `exec` and time how long `docker stop` takes.

Undo each change before trying the next.

## If you're stuck

1. Both users need the same checks. Looping over two `(user_id, expected source)` pairs keeps it concise.
2. Too few items and duplicates can share one check. Don't report the same issue twice for a single response.

## Interview questions

- If the server listens on `127.0.0.1`, why can't you reach it from outside the container?
- Why aren't numpy and pandas in the image?
- What are the pros and cons of putting the recommendation file into the image?
