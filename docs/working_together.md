# Working together

There are two of us and we both write code. Each of us owns one area from start to finish. That way nobody sits around waiting, and at the end we can both say "I built this".

| | Recommender | AI tools |
|---|---|---|
| Owns | Split by time, popularity, ALS, Two-Tower, ranking model, recommendation API, PostgreSQL, reordering 1, self-check | Data analysis, metrics, text and picture vectors, taste text, review search, product tools, filters, reordering 2, the 30 requests |
| Hands over | 20 candidates per user | Score tables, vectors, taste texts, search results |

Some things we do together: the study in week 1, all of week 4, the agent and the comparison in week 7, and the assistant, report and demo in week 8.

## How a week goes

We start with half an hour together. Open the weekly guide, go through the discussion, and agree on what we build, what counts as done and which files we exchange ([data formats](data_formats.md)). Write the inputs you'll test and the expected results into the issue before the code exists. It's hard to be honest about that afterwards.

Then everybody builds, one branch per issue and small pull requests. In each one, name the file to read first and what to look at. If the other side isn't ready, make some data with `python scripts/make_sample_data.py` and keep going.

We read each other's pull requests within 48 hours. Write two or three sentences on what you think the change does and ask about anything unclear or risky. A question is a perfectly good review. Also run what the other one built. The weekly guide says what to try. If something goes wrong, open a problem report.

At the end of the week we take another half hour. For each problem we decide to fix it now, postpone it, or write it down as a limitation, and we mark each other's work in the [weekly record](../project/06_weekly_record.md). Then each of us explains in five minutes how the other one's part works. If you can't, you've found out what to read next.

The rule we don't bend: nobody merges their own change without the other's approval.

When we build something together, one types and the other reads along and thinks ahead. Swap every 30 minutes or at every step.

## Setup

You need [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/). uv installs packages and creates virtual environments, and it downloads Python 3.13 if you don't have it.

```bash
git clone https://github.com/Algorythmsz/video-game-shopping-recsys.git
cd video-game-shopping-recsys
uv venv --python 3.13
source .venv/bin/activate
uv pip install -r requirements.txt -c constraints.txt
python --version                       # should say 3.13
```

`uv venv` creates a virtual environment in the folder `.venv`. That's a separate place for the packages of this project, so they don't get mixed up with other projects. Each of us creates our own. The folder stays out of Git, and what we share are the `requirements` files and `constraints.txt`, which fixes the versions.

- Run `source .venv/bin/activate` in every new terminal. `deactivate` leaves the environment again.
- Install with `uv pip install`. Plain `pip` isn't in an environment made by uv, so it may be missing or install somewhere else.
- In VS Code, choose `.venv` under **Python: Select Interpreter**.
- If the environment has the wrong Python version or is broken, `uv venv --python 3.13 --clear` replaces it with an empty one. Activate it and install the packages again.
- If you need a new package, add it to the right `requirements` file in a pull request, so the other one gets it too.

Add `-r requirements-api.txt` in week 3, `-r requirements-models.txt` in week 5, `-r requirements-db.txt` in week 6, and `-r requirements-ai.txt` when one of the AI guides asks for it. The commands are for macOS and Linux. On Windows, use [WSL](https://learn.microsoft.com/windows/wsl/install).

## Trying out a pull request

```bash
git fetch origin pull/12/head:pr-12    # 12 is the number of the pull request
git switch pr-12
python scripts/course.py check 3       # 3 is the week. 1-2 would be one exercise
git switch main
```

## Reading code you didn't write

Start with the text between `"""`, it says what goes in and what comes out. Then read the test, because every test is a small example with the expected answer. Only then go through the lines, and ask yourself what happens if the input is empty, huge or wrong.

If you still can't explain a change after ten minutes, say so in the review. Often it's the code that needs a better name.

## GitHub settings

- Invite each other under **Settings → Collaborators**.
- Under **Settings → Branches**, protect `main`: require one approval and the check named `course`.
- Never commit reviews, pictures, product files, keys or `.env`. `.gitignore` blocks the usual places, but look at your changes before you commit.

## If one of us stops

Turn off the approval rule and go on with the same steps. Review your own code at least a day after writing it. Both areas together are about 110 hours.

## Credit

Everybody commits, reviews and comments from their own account. Use `Co-authored-by` only for code we really wrote together. When you talk about the project, the overall results are ours, and "I" is for what you did yourself.

Before we start, we should agree on a license for the code and on how each of us may use the work later.
