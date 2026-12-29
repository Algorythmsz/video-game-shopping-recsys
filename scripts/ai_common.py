"""Paths and loading shared by the ai_ scripts. (Provided)"""

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

import _setup  # noqa: F401

from gamerec import paths


@dataclass(frozen=True)
class Files:
    """The files of one period. GAMEREC_HOME=sample switches everything to the invented data."""

    period: str  # "valid" for choosing prompts and settings, "test" for the one final run

    @property
    def folder(self) -> Path:
        return paths.period_dir(self.period)

    @property
    def cases(self) -> Path:
        return self.folder / "eval_cases.parquet"

    @property
    def candidates(self) -> Path:
        return self.folder / "candidates_top20.parquet"

    @property
    def tastes(self) -> Path:
        return self.folder / "tastes.jsonl"

    @property
    def review_vectors(self) -> Path:
        return self.folder / "review_text_vectors.npz"

    @property
    def results(self) -> Path:
        return paths.RESULTS / "reordering" / self.period


def parser(doc: str) -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    result.add_argument("--period", choices=["valid", "test"], default="valid", help="default: valid")
    return result


def need(path: Path, how: str) -> Path:
    if not path.exists():
        sys.exit(f"{path} is missing. {how}")
    return path


def files_of(args) -> Files:
    files = Files(args.period)
    need(paths.PRODUCTS, "Run scripts/prepare_data.py, or put GAMEREC_HOME=sample in front to use the invented data.")
    return files


def need_handover(files: Files) -> None:
    """The two files from the recommender part (exercise 3-2)."""
    for path in (files.cases, files.candidates):
        need(path, f"Run scripts/rank_candidates.py --period {files.period} (exercise 3-2) first.")


def choose_users(files: Files, n: int):
    """The users of the comparison: (their cases, their candidates, user ids, share_reached)."""
    from gamerec.ai.formats import load_candidates, load_cases, load_reviews
    from gamerec.ai.taste import pick_users, readable_users

    need_handover(files)
    cases, candidates = load_cases(files.cases), load_candidates(files.candidates)
    ends = {u: c.history_end_ms for u, c in cases.items() if c.target_product_id in candidates.get(u, ())}
    readable = readable_users(ends, load_reviews(paths.REVIEWS, user_ids=ends))
    return cases, candidates, *pick_users(cases, candidates, readable, n)


def get_llm(fake: bool, model: str | None = None):
    if fake:
        from gamerec.ai.fake_llm import FakeLLM

        print("Fake LLM: this run checks the code. Its numbers mean nothing.")
        return FakeLLM()
    from gamerec.ai.llm import DEFAULT_MODEL, ClaudeLLM

    return ClaudeLLM(model or DEFAULT_MODEL)


def get_embed(kind: str, model_name: str | None = None):
    """The embedding to use. A vector file remembers its model, and queries must use the same one."""
    from gamerec.ai.embedding import E5_MODEL, embed_with_hash, load_e5

    if model_name == "hash":
        return embed_with_hash
    if model_name not in (None, E5_MODEL):
        sys.exit(f"these vectors were made with {model_name}. Make them again.")
    return load_e5(kind)
