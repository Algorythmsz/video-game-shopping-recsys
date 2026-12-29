"""A fake LLM, so every script runs to the end without a key and for free.

It only matches words. Its results say nothing about quality, so keep them out of the report.
"""

import json
import re
from types import SimpleNamespace

from gamerec.ai.llm import Reply

DISLIKE = re.compile(r"I hate (?:the )?([^.!]+)", re.I)


def _lines(prompt: str, tag: str) -> list[dict]:
    block = prompt.split(f"<{tag}>\n")[1].split(f"</{tag}>")[0]
    return [json.loads(line) for line in block.splitlines() if line]


def _order(prompt: str) -> list[str]:
    tastes = _lines(prompt, "tastes")

    def words(polarity):
        return {w for t in tastes for w in re.findall(r"\w{4,}", t.get(polarity, "").lower())}

    likes, dislikes = words("likes"), words("dislikes")

    def score(item):
        text = set(re.findall(r"\w{4,}", (item["title"] + " " + item["description"]).lower()))
        return len(text & likes) - len(text & dislikes)

    return [item["label"] for item in sorted(_lines(prompt, "candidates"), key=score, reverse=True)]


class FakeLLM:
    model = "fake"

    def ask(self, system, prompt, schema):
        if "tastes" in schema.model_fields:
            found = []
            for review in _lines(prompt, "reviews"):
                words = " ".join(review["text"].split()[:8])
                if review["stars"] != 3:
                    polarity = "likes" if review["stars"] > 3 else "dislikes"
                    found.append(
                        {"text": words, "polarity": polarity, "review_id": review["review_id"], "quote": words}
                    )
            data = {"tastes": found[:8]}
        else:
            order = _order(prompt)
            data = {"order": order, "reasons": [{"label": order[0], "reason": "Shares words with the tastes."}]}
        return Reply(schema.model_validate(data), "end_turn", len(prompt) // 4, 100)

    def respond(self, system, messages, tools):
        names = {tool["name"] for tool in tools}
        last = messages[-1]["content"]
        results = [] if isinstance(last, str) else [json.loads(r["content"]) for r in last if not r["is_error"]]
        step = self._reorder(messages, results) if "finish" in names else self._assist(last, results)
        if step:
            content = [SimpleNamespace(type="tool_use", id=f"t{len(messages)}", name=step[0], input=step[1])]
        else:
            content = [SimpleNamespace(type="text", text="(fake LLM) I did not really read your request.")]
        usage = SimpleNamespace(input_tokens=len(str(messages)) // 4, output_tokens=60)
        return SimpleNamespace(stop_reason="tool_use" if step else "end_turn", content=content, usage=usage)

    def _reorder(self, messages, results):
        order = _order(messages[0]["content"])
        if not results:
            return "look_up_reviews", {"label": order[0], "question": "fun to play"}
        reviews = results[0]["reviews"]
        review_id = reviews[0]["review_id"] if reviews else None
        reason = {"label": order[0], "reason": "Shares words with the tastes.", "review_id": review_id}
        return "finish", {"order": order, "reasons": [reason]}

    def _assist(self, last, results):
        if isinstance(last, str):
            if match := DISLIKE.search(last):
                return "propose_taste", {"text": match[1].strip(), "polarity": "dislikes"}
            limit = re.search(r"under \$(\d+)", last)
            conditions = {"max_price": float(limit[1]) if limit else None}
            return "find_products", {"words": None, "conditions": conditions}
        if results and results[0].get("products"):
            picks = [
                {"product_id": p["product_id"], "reason": "Fits your conditions.", "review_id": None, "quote": None}
                for p in results[0]["products"][:3]
            ]
            return "show_products", {"picks": picks}
        return None
