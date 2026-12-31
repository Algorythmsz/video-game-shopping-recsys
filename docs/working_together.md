# Working Together

This project is structured for two engineers working in parallel with clear end-to-end ownership. Each developer owns one track from implementation through evaluation, minimizing handoff bottlenecks while giving both contributors complete ownership of a major subsystem.

| | Recommender track | AI tools track |
|---|---|---|
| Owns | Chronological split, popularity baseline, ALS, Two-Tower, LightGBM ranker, recommendation API, PostgreSQL, Reordering 1, answer self-check | Exploratory data analysis, evaluation metrics, text and image embeddings, taste text, review search, product lookup tools, filters, Reordering 2, 30-request eval suite |
| Hands off | Top-20 candidates per user | Metric tables, embeddings, taste texts, review search results |

**Joint milestones**: Week 1 system design study, Week 4 containerization and deployment, Week 7 agent and four-way comparison, and Week 8 shopping assistant, final report, and demo.

## Weekly Cadence

1. **Kickoff (30 min)**: Review the weekly guide and discussion topic, confirm scope and acceptance criteria, and verify shared file contracts ([`data_formats.md`](data_formats.md)). Define test inputs and expected outputs in each GitHub issue before writing code.
2. **Parallel implementation**: Use one feature branch per issue and open small, focused pull requests. Note the starting file and key areas to inspect in each PR description. If an upstream artifact from the other track is not ready yet, run against synthetic sample data (`python scripts/make_sample_data.py`).
3. **Code review (within 48 hours)**: Summarize what the change does in two or three sentences, call out edge cases or risks, and test the branch locally following the weekly guide. Open an issue for any defects found.
4. **Weekly wrap-up (30 min)**: Triage open issues (fix now, defer, or document as a limitation), update the [weekly record](../project/06_weekly_record.md), and spend five minutes each explaining the other track's implementation to keep shared architectural context high.

**Non-negotiable rule**: Neither developer merges their own pull request without the other's approval.

For paired sessions, one developer drives while the other navigates and reviews ahead, swapping every 30 minutes or at each step.

## Setup

Prerequisites: [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), which manages virtual environments, installs packages, and automatically downloads Python 3.13 if missing.

```bash
git clone https://github.com/Algorythmsz/video-game-shopping-recsys.git
cd video-game-shopping-recsys
uv venv --python 3.13
source .venv/bin/activate
uv pip install -r requirements.txt -c constraints.txt
python --version                       # expected: 3.13.x
```

`uv venv` creates a virtual environment in the folder `.venv`. That's a separate place for the packages of this project, so they don't get mixed up with other projects. Each of us creates our own. The folder stays out of Git, and what we share are the `requirements*.txt` files and `constraints.txt`, which pins the versions.

- Activate the environment with `source .venv/bin/activate` in each new shell (`deactivate` exits it).
- Always install packages with `uv pip install`. Plain `pip` isn't in an environment made by uv, so it may be missing or install somewhere else.
- In VS Code, select `.venv` via **Python: Select Interpreter**.
- If the environment has the wrong Python version or is broken, `uv venv --python 3.13 --clear` replaces it with an empty one. Activate it and install the packages again.
- When adding a dependency, include it in the appropriate `requirements*.txt` file within the PR.

Additional requirement sets are installed as needed: `-r requirements-api.txt` (Week 3), `-r requirements-models.txt` (Week 5), `-r requirements-db.txt` (Week 6), and `-r requirements-ai.txt` (as specified in the AI guides). Commands target macOS and Linux; on Windows, use [WSL](https://learn.microsoft.com/windows/wsl/install).

## Reviewing a Pull Request Locally

```bash
git fetch origin pull/12/head:pr-12    # replace 12 with the PR number
git switch pr-12
python scripts/course.py check 3       # week number (or single exercise ID, e.g., 1-2)
git switch main
```

## Code Review Guidelines

Read docstrings first to verify inputs and outputs, then read the tests as executable examples, and finally inspect the implementation for edge cases (empty, oversized, or malformed inputs). If a change still isn't clear after ten minutes, flag it in the review—unclear naming or structure is worth fixing early.

## Repository Settings

- Add both contributors under **Settings → Collaborators**.
- Protect `main` under **Settings → Branches**: require 1 approving review and the `course` status check.
- Never commit raw reviews, product metadata, images, API keys, or `.env` files. Verify `git diff` before committing even with `.gitignore` in place.

## Solo Execution

If running this project solo, disable the required-approval branch rule and follow the same issue/PR workflow, self-reviewing each PR at least 24 hours after writing it. Total combined effort across both tracks is roughly 110–185 hours depending on depth.

## Attribution & Licensing

Each contributor commits, reviews, and comments under their own GitHub account. Use `Co-authored-by` only for paired commits. Before publishing externally, agree on a repository code license and attribution conventions.
