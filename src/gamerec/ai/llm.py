"""The only file that calls the Claude API. (given)

The tests never call it, their fake LLMs have the same two methods, `ask` and `respond`. For real calls you need
`uv pip install -r requirements-ai.txt -c constraints.txt` and a key in the environment variable ANTHROPIC_API_KEY.
We checked the API format and the prices on 2026-12-29 (platform.claude.com/docs). Look at the prices again before a big run.
"""

import json
import os
from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, ValidationError

DEFAULT_MODEL = os.environ.get("GAMEREC_LLM", "claude-haiku-5-5")

# Dollars per million tokens (input, output)
PRICES = {
    "claude-opus-5-6": (4.00, 20.00),
    "claude-sonnet-5-6": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),  # prompts of up to 100,000 tokens
}


class LLMError(Exception):
    """We got no reply, for example because of the network, a timeout or a usage limit."""


@dataclass(frozen=True)
class Reply:
    data: Any  # an object of the requested schema. Trust it only if stop_reason is "end_turn"
    stop_reason: str
    input_tokens: int
    output_tokens: int  # includes tokens spent on thinking


def as_data(item: dict) -> str:
    """One JSON line for a prompt, escaped so a review can't close a <tag> of the prompt."""
    return json.dumps(item, ensure_ascii=False).replace("<", "\\u003c")


class ClaudeLLM:
    def __init__(self, model: str = DEFAULT_MODEL, effort: str = "low", timeout: float = 60.0):
        import anthropic

        self._api = anthropic
        self._client = anthropic.Anthropic(timeout=timeout, max_retries=2)
        self.model, self.effort = model, effort

    def _create(self, output_config: dict, **kwargs):
        try:
            return self._client.messages.create(
                model=self.model,
                max_tokens=8000,
                output_config={"effort": self.effort, **output_config},
                **kwargs,
            )
        except self._api.APIError as error:  # the error left after the SDK's own retries
            raise LLMError(type(error).__name__) from error

    def ask(self, system: str, prompt: str, schema: type[BaseModel]) -> Reply:
        """One question, one structured answer."""
        json_schema = self._api.transform_schema(schema)
        reply = self._create(
            {"format": {"type": "json_schema", "schema": json_schema}},
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        data, stop_reason = None, reply.stop_reason
        if stop_reason == "end_turn":  # don't read cut-off or refused replies
            text = "".join(block.text for block in reply.content if block.type == "text")
            try:
                data = schema.model_validate_json(text)
            except ValidationError:
                stop_reason = "bad_json"
        return Reply(data, stop_reason, reply.usage.input_tokens, reply.usage.output_tokens)

    def respond(self, system: str, messages: list[dict], tools: list[dict]) -> Any:
        """The next step of an agent: an object with stop_reason, content and usage.

        content mixes blocks whose type is "thinking", "text" or "tool_use".
        Send content back unchanged in the next request.
        """
        return self._create({}, system=system, messages=messages, tools=tools)


class Meter:
    """Wraps an LLM and counts calls and tokens. Use a new one for each user."""

    def __init__(self, llm):
        self.llm, self.model = llm, llm.model
        self.calls = self.input_tokens = self.output_tokens = 0

    def _count(self, input_tokens: int, output_tokens: int) -> None:
        self.input_tokens += input_tokens
        self.output_tokens += output_tokens

    def ask(self, system, prompt, schema):
        self.calls += 1
        reply = self.llm.ask(system, prompt, schema)
        self._count(reply.input_tokens, reply.output_tokens)
        return reply

    def respond(self, system, messages, tools):
        self.calls += 1
        reply = self.llm.respond(system, messages, tools)
        self._count(reply.usage.input_tokens, reply.usage.output_tokens)
        return reply

    def usd(self) -> float:
        price_in, price_out = PRICES.get(self.model, (0.0, 0.0))
        return (self.input_tokens * price_in + self.output_tokens * price_out) / 1_000_000
