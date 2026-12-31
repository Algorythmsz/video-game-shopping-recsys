# 6-1: README and demo

*Week 8, together, about 2 hours. You need the report from 7-9.*

Most visitors will spend about a minute on this repo. We want them to understand what we built, what we learned, and how to run it if they're interested.

## The README

The current README is written for the two of us. Move it to `docs/setup.md` and write a new one for visitors. It should include:

1. One sentence explaining what this does and who it's for
2. A screenshot or short recording of the assistant running on the sample shop, since we can't show real reviews
3. The comparison table from week 7 with intervals, response time, and cost—including rows where AI lost
4. One architecture diagram showing how the pieces fit together
5. Who built what, and what we built together, linking two pull requests each
6. What this dataset can't show
7. How to run it on the sample shop in ten minutes

Then hand it to someone who has never seen the project and watch them follow step 7. Don't help—just note where they get stuck.

## The demo (three minutes)

| Time | What to show |
|---|---|
| 0:00 | The problem: same five stars, different reasons |
| 0:30 | The recommendation API running with Docker Compose |
| 1:00 | One natural-language request, with the source review behind each reason |
| 2:00 | Something going wrong, and how the service handles it |
| 2:30 | The results table, and what we'd recommend |

Record it once as a backup in case something breaks live. Since we don't have a public URL, the recording is also what you can share with people. The optional [Cloud Run guide](1-5b_cloud_run.md) gives you a live URL if you want one.

## Before anyone sees it

- [ ] no keys, private addresses, or real reviews in files, images, or old commits
- [ ] every reported number has the command that reproduces it
- [ ] limitations are documented upfront, so nobody has to ask
