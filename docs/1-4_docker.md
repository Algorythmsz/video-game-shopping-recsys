# 1-4: Docker, and a check after deploying

*Week 4, together, about 3 hours. Code: `check_service` in [`smoke.py`](../src/gamerec/smoke.py). Tests: `python scripts/course.py check 1-4`. Running the container needs 1-3.*

All tests can pass and the deployment can still be broken. The recommendation file didn't make it into the image, the port is wrong, or the outside world isn't allowed in. So right after every deployment we call the real URL a few times and look at the answers. People call this a smoke test.

`check_service` gets the function that sends requests as an argument. In the tests that's a fake, after a deployment it's real HTTP.

As for how to package the thing:

| | Good | Bad |
|---|---|---|
| Copy the code to a server | Quick, once | Works on that server and nobody can repeat it |
| Docker image (we do this) | The same package runs on a laptop, Cloud Run and Kubernetes | You have to learn to keep it small and safe |
| Buildpacks, where Cloud Run builds it from source | No Dockerfile | You see less of what's going on, and running it locally is harder |

We need the same image in two places this week, so Docker it is.

## What to do

Write `check_service` first (an hour and a half or so). Then read [`deploy/Dockerfile`](../deploy/Dockerfile) line by line. It's finished, but you should know what each line does. Then build it, start it and check it:

```bash
docker build -f deploy/Dockerfile -t game-recs .
docker run --rm -p 8080:8080 game-recs
# in another terminal
python src/gamerec/smoke.py http://127.0.0.1:8080 artifacts/recommendations.jsonl
```

Now break it on purpose, one thing at a time, and see whether the check notices:

- Change `--host 0.0.0.0` to `127.0.0.1`.
- Move `RUN pip install` below `COPY artifacts/...`, change only the recommendation file, and build again. What got slower?
- Take out `exec` and time how long `docker stop` needs.

Undo each one before you try the next.

## If you're stuck

1. Both users need the same checks. A loop over two `(user_id, expected source)` pairs keeps it short.
2. Too few items and duplicates can share a condition. Don't report the same problem twice for one response.

## Interview questions

- If the server listens on `127.0.0.1`, why can't you reach it from outside the container?
- Why aren't numpy and pandas in the image?
- What are the pros and cons of putting the recommendation file into the image?
