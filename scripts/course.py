"""See where you are in the eight weeks, check a week or an exercise, and set up the GitHub issues.

python scripts/course.py                 # progress
python scripts/course.py check 4         # tests of week 4
python scripts/course.py check 2-1       # tests of one exercise
python scripts/course.py issues --repo owner/name --start 2027-01-04 --dry-run

GitHub Actions uses two more commands: requirements and ci.
It needs only the standard library, except that check and ci run pytest.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".venv", "venv", "node_modules", "data", "sample", ".git", ".pytest_cache"}
OWNERS = {"recommender": "recommender developer", "ai_tools": "AI tools developer", "both": "both, together"}
COURSE = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
EXERCISES = {e["id"]: {**e, "week": w["week"]} for w in COURSE["weeks"] for e in w["exercises"]}


def todos_left(exercise: dict) -> list[str]:
    """The blanks of an exercise that are still empty: a NotImplementedError in code, a TODO comment in YAML."""
    left = []
    for path, markers in exercise["stubs"].items():
        text = (ROOT / path).read_text(encoding="utf-8")
        for marker in markers:
            blank = rf"^\s*#\s*{re.escape(marker)}\b" if path.endswith(".yaml") else rf"^\s*raise NotImplementedError.*#\s*{re.escape(marker)}\s*$"
            if re.search(blank, text, re.M):
                left.append(f"{path} {marker}")
    return left


def is_done(exercise: dict) -> bool:
    """An exercise counts as done when none of its stubs are left. Only exercises with code can be done."""
    return bool(exercise["stubs"]) and not todos_left(exercise)


def progress(exercise: dict) -> str:
    if not exercise["stubs"]:
        return f"{exercise['id']} -"  # no code to write, so this script cannot tell
    total, left = sum(map(len, exercise["stubs"].values())), len(todos_left(exercise))
    return f"{exercise['id']} " + ("done" if left == 0 else f"{total - left}/{total}")


def show_progress() -> None:
    for week in COURSE["weeks"]:
        print(f"Week {week['week']}  {week['title']}")
        for owner, name in OWNERS.items():
            if mine := [progress(e) for e in week["exercises"] if e["owner"] == owner]:
                print(f"    {name:<22} {'   '.join(mine)}")
    print("\nOpen the guide of your week in weeks/. '-' marks exercises without code to write. 'done' means filled in, not tested.")


def pytest_run(tests: list[str], extra_env: dict[str, str] | None = None) -> int:
    command = [sys.executable, "-m", "pytest", "-q", *tests]
    print("$", " ".join(["pytest", "-q", *tests]), flush=True)
    return subprocess.run(command, cwd=ROOT, env={**os.environ, **(extra_env or {})}).returncode


def check(target: str) -> int:
    if target in EXERCISES:
        chosen = [EXERCISES[target]]
    elif target.isdigit() and 1 <= int(target) <= len(COURSE["weeks"]):
        chosen = [e for e in EXERCISES.values() if e["week"] == int(target)]
    else:
        sys.exit(f"'{target}' is not a week (1 to {len(COURSE['weeks'])}) or an exercise such as {', '.join(list(EXERCISES)[:6])}")
    for e in chosen:
        if left := todos_left(e):
            print(f"Exercise {e['id']} still has {len(left)} to fill in: {', '.join(left)}")
        for need in e["needs"]:
            if todos_left(EXERCISES[need]) and need not in [c["id"] for c in chosen]:
                print(f"Exercise {e['id']} also uses exercise {need}, which is not finished.")
    tests = [t for e in chosen for t in e["tests"]]
    if not tests:
        print("Nothing to run here. Follow the 'Done when' list in the weekly guide.")
        return 0
    return pytest_run(tests)


def requirements() -> None:
    """Print the pip arguments for the exercises that are filled in."""
    files = ["requirements.txt"]
    for e in to_test():
        files += e["requirements"]
    print(" ".join(f"-r {f}" for f in dict.fromkeys(files)))


def to_test() -> list[dict]:
    """Exercises that are filled in and do not wait for another one, plus the finished code that came with the course."""
    return [e for e in EXERCISES.values()
            if (is_done(e) or (e["given"] and not e["stubs"])) and not any(todos_left(EXERCISES[n]) for n in e["needs"])]


def ci() -> int:
    """Test every exercise that is filled in. Work that is not started or half done never fails the build."""
    ready = to_test()
    lines = ["| Exercise | Owner | Status |", "|---|---|---|"]
    for e in EXERCISES.values():
        if e["stubs"]:
            total, left = sum(map(len, e["stubs"].values())), len(todos_left(e))
            waits = [n for n in e["needs"] if todos_left(EXERCISES[n])]
            status = ("not started" if left == total else f"in progress, {total - left} of {total}" if left
                      else f"filled in, waits for {', '.join(waits)}" if waits else "filled in, tested in this run")
            lines.append(f"| {e['id']}. {e['title']} | {OWNERS[e['owner']]} | {status} |")
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as file:
            file.write("## Exercises\n\n" + "\n".join(lines) + "\n")
    print("\n".join(lines))
    if not ready:
        print("\nNo exercise is ready to test yet. That is not a failure.")
        return 0
    # COURSE_CI makes tests/conftest.py skip a test that reaches a stub of another, unfinished exercise.
    return pytest_run([t for e in ready for t in e["tests"]], {"COURSE_CI": "1"})


def validate() -> int:
    """Check that everything course.json and the documents point to exists."""
    problems = []
    for e in EXERCISES.values():
        for path in [e["doc"], *e["stubs"], *e["tests"], *e["notes"]]:
            if not (ROOT / path).exists():
                problems.append(f"course.json, exercise {e['id']}: {path} does not exist")
    listed = {t for e in EXERCISES.values() for t in e["tests"]}
    for path in (ROOT / "tests").rglob("test_*.py"):
        name = path.relative_to(ROOT).as_posix()
        if name not in listed:
            problems.append(f"{name} belongs to no exercise in course.json")
    linked = set()
    pages = [p for p in ROOT.rglob("*.md") if not SKIP & set(p.relative_to(ROOT).parts)]
    for page in pages:
        text = re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.S)
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"[a-z]+:|#|\[\[", link):
                continue
            target = (page.parent / link.split("#")[0]).resolve()
            if not target.exists():
                problems.append(f"{page.relative_to(ROOT)}: broken link {link}")
            if page.name == "README.md":
                linked.add(target)
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
    new = [f for f in files if f and not f.endswith(("README.md", "__init__.py")) and (ROOT / f).resolve() not in linked]
    if new:
        print("Reminder, not an error. No README explains these files yet:\n  " + "\n  ".join(new))
    print("\n".join(problems) or "All files and links exist.")
    return bool(problems)


def github(method: str, path: str, body: dict | None = None):
    command = ["gh", "api", "-X", method, path] + (["--input", "-"] if body else [])
    result = subprocess.run(command, input=json.dumps(body) if body else None, capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"{method} {path} failed: {result.stderr.strip() or result.stdout.strip()}")
    return json.loads(result.stdout or "null")


def github_list(path: str) -> list[dict]:
    items, page = [], 1
    while batch := github("GET", f"{path}?state=all&per_page=100&page={page}"):
        items += batch
        page += 1
    return items


def exercise_issue(e: dict, label: str, guide: str) -> dict:
    todo = "\n".join(f"- [ ] `{path}` {marker}" for path, markers in e["stubs"].items() for marker in markers)
    other = {"recommender": "AI tools developer", "ai_tools": "recommender developer"}.get(e["owner"])
    body = f"**Guide:** `{e['doc']}`, week {guide}\n**Owner:** {OWNERS[e['owner']]}\n**Time:** about {e['hours']} h\n"
    body += f"**Reads and approves it:** {other}\n\n" if other else "One types, the other checks. Swap at every step.\n\n"
    body += f"## To do\n\n{todo or '- [ ] Follow the guide'}\n"
    body += "".join(f"- [ ] Fill in `{note}`\n" for note in e["notes"])
    if e["tests"]:
        body += f"\n## Check\n\n```bash\npython scripts/course.py check {e['id']}\n```\n"
    if e["stubs"]:
        body += "\n## Agreed before building\n\nInputs to test and expected results. Write them before the code:\n\n| Input | Expected result |\n|---|---|\n| | |\n"
    return dict(title=f"[{label}] {e['id']}. {e['title']}", body=body, labels=["together" if e["owner"] == "both" else e["owner"].replace("_", "-")])


def review_issue(week: dict, label: str, guide: str) -> dict:
    def box(rows: list[str]) -> str:
        return "\n".join(f"- [ ] {row}" for row in rows)

    check = week["check"]
    return dict(
        title=f"[{label}] Discuss, check each other and close the week",
        body=f"**Guide:** {guide}\n**Owner:** both, together\n\n"
             f"## Decide before building\n\n**{week['question']}** Options and examples: `discussions/week{week['week']}.md`\n\n{box(week['decide'])}\n\n"
             f"## The recommender developer checks\n\n{box(check['recommender'])}\n\n## The AI tools developer checks\n\n{box(check['ai_tools'])}\n\n"
             f"## Done when\n\n{box(week['done_when'])}\n- [ ] The week is recorded in `project/06_weekly_record.md`\n",
        labels=["together"])


def plan_issues() -> list[dict]:
    """One milestone per week, with one issue per exercise and task and one to close the week."""
    plans = []
    for week in COURSE["weeks"]:
        label, guide = f"Week {week['week']}", f"`{week['guide']}`"
        issues = []
        if week["week"] == 1:
            issues.append(dict(
                title="[Week 1] Study the whole pipeline",
                body="**Guide:** `study/README.md`\n**Owner:** both, together\n\n- [ ] Meeting 1: steps 1 to 4\n- [ ] Meeting 2: steps 5 to 12\n\n"
                     "You are finished when both of you can do these without notes:\n\n" + "\n".join(f"- [ ] {d}" for d in COURSE["study_done_when"]) + "\n",
                labels=["study"]))
        issues += [exercise_issue(e, label, guide) for e in week["exercises"] if e["hours"]]
        for t in week["tasks"]:
            output = f"\n**Write it in:** `{t['output']}`" if t["output"] else ""
            issues.append(dict(title=f"[{label}] {t['title']}", body=f"{t['detail']}\n\n**Guide:** {guide}\n**Owner:** {OWNERS[t['owner']]}\n**Time:** about {t['hours']} h{output}\n", labels=["writing"]))
        issues.append(review_issue(week, label, guide))
        plans.append(dict(title=f"{label}. {week['title']}", description=week["goal"], issues=issues))
    return plans


def create_issues(repo: str, start: date | None, dry_run: bool) -> None:
    """Create what is missing. Running it again does not create anything twice."""
    plans = plan_issues()
    if start:
        end = start - timedelta(days=1)
        for plan in plans:
            end += timedelta(weeks=1)
            plan["due"] = end
    if dry_run:
        for plan in plans:
            due = f" (due {plan['due']})" if start else ""
            print(f"{plan['title']}{due}")
            for issue in plan["issues"]:
                print(f"  {issue['title']}  {issue['labels']}")
        print(f"\n{len(plans)} milestones, {sum(len(p['issues']) for p in plans)} issues")
        return
    milestones = {m["title"]: m["number"] for m in github_list(f"repos/{repo}/milestones")}
    existing = {i["title"] for i in github_list(f"repos/{repo}/issues")}
    labels = {label["name"] for label in github_list(f"repos/{repo}/labels")}
    for name in ("study", "recommender", "ai-tools", "together", "writing", "problem"):
        if name not in labels:
            github("POST", f"repos/{repo}/labels", {"name": name, "color": "d4c5f9"})
    for plan in plans:
        if plan["title"] not in milestones:
            body = {"title": plan["title"], "description": plan["description"]}
            if start:
                body["due_on"] = f"{plan['due']}T12:00:00Z"
            milestones[plan["title"]] = github("POST", f"repos/{repo}/milestones", body)["number"]
        for issue in plan["issues"]:
            if issue["title"] not in existing:
                github("POST", f"repos/{repo}/issues", {**issue, "milestone": milestones[plan["title"]]})
                time.sleep(1)  # GitHub limits how quickly one account may create content
        print(plan["title"], flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("status", help="show progress (default)")
    commands.add_parser("check", help="run the tests of a week or an exercise").add_argument("target")
    issues = commands.add_parser("issues", help="create milestones and issues with the gh command")
    issues.add_argument("--repo", required=True, help="owner/name")
    issues.add_argument("--start", type=date.fromisoformat, help="first day of week 1, to set due dates")
    issues.add_argument("--dry-run", action="store_true")
    commands.add_parser("requirements")
    commands.add_parser("ci")
    commands.add_parser("validate", help="check files and links")
    args = parser.parse_args()
    if args.command == "check":
        return check(args.target)
    if args.command == "issues":
        create_issues(args.repo, args.start, args.dry_run)
    elif args.command == "requirements":
        requirements()
    elif args.command == "ci":
        return ci()
    elif args.command == "validate":
        return validate()
    else:
        show_progress()
    return 0


if __name__ == "__main__":
    sys.exit(main())
