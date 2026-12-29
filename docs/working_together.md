# Working together: two developers, two areas

Both of you write code. Each owns one area from start to finish, so neither waits for the other and both can say "I built this".

| | Recommender developer | AI tools developer |
|---|---|---|
| Owns | Split by time, popularity, ALS, Two-Tower, ranking model, recommendation API, reordering 1 | Data analysis, metrics, text and picture vectors, taste text, review search, product tools, filters, reordering 2, the 30 requests |
| Hands over | 20 candidates per user | Score tables, vectors, taste texts, search results |

**Together:** the study in week 1, everything in week 4, the reordering agent and the comparison in week 7, the assistant, report and demo in week 8.

## A week

1. **Decide (30 minutes, together).** Open the weekly guide and go through the discussion. Agree on what to build, what counts as done and the format of what you exchange ([data formats](data_formats.md)). Write the inputs to test and the expected results in the issue **before** the code exists. This keeps you from changing the criteria after seeing the results.
2. **Build.** One branch per issue, small pull requests. Each names the file to read first and what to check. If the other side is not ready, continue with `python scripts/make_sample_data.py`.
3. **Read (within 48 hours).** Read the other's change, sum it up in two or three sentences and ask about anything unclear or risky. A question is a good review.
4. **Test.** Run what the other one built. Follow "Check each other" in the weekly guide and open a problem report for everything that goes wrong.
5. **Close (30 minutes, together).** Decide for each problem: fix now, postpone, or record as a limitation. Each of you marks the other's work in the [weekly record](../project/06_weekly_record.md). Then explain in five minutes how **the other's** part works.

**One rule above all: nobody merges their own change without the other's approval.**

When you build something together, one types and the other reads and thinks ahead. Swap every 30 minutes or at every step.

## Set up

You need [Git](https://git-scm.com/downloads) and [Python 3.13](https://www.python.org/downloads/).

```bash
git clone https://github.com/Algorythmsz/video-game-shopping-recsys.git
cd video-game-shopping-recsys
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -c constraints.txt
```

Add `-r requirements-api.txt` in week 3, `-r requirements-models.txt` in week 5 and `-r requirements-ai.txt` when a guide of the AI part asks for it. The commands are written for macOS and Linux. On Windows, use [WSL](https://learn.microsoft.com/windows/wsl/install).

## Test a pull request

```bash
git fetch origin pull/12/head:pr-12    # 12 is the number of the pull request
git switch pr-12
python scripts/course.py check 3       # 3 is the week. 1-2 would be one exercise
git switch main
```

## Read code you did not write

- Start with the text between `"""`. It says what goes in and what comes out.
- Read the test next. Each one is a small example with an expected answer.
- Only then read the lines. Ask: what happens when the input is empty, very large or wrong?
- If you cannot explain a change after ten minutes, say so in the review. Often the code needs a better name.

## Settings on GitHub

- Invite each other under **Settings → Collaborators**.
- Under **Settings → Branches**, protect `main`: require one approval and the check named `course`.
- Never commit reviews, pictures, product files, keys or `.env`. `.gitignore` blocks the usual places, but look at every change before you commit it.

## If one of you stops

Turn off the approval rule and go on in the same steps. Do the checks yourself, at least a day after writing the code. Both areas together are about 110 hours.

## Credit

- Everyone commits, reviews and comments from their own account. Add `Co-authored-by` only for code you really wrote together.
- Call overall results the team's. Say "I" for what you did yourself and "we" for the rest.
- Agree before you start on the licence of the code and on how each of you may use the work later.
