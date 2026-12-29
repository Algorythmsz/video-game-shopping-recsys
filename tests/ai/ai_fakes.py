"""Made-up products and reviews and a scripted LLM, for the tests of the AI part."""

from types import SimpleNamespace

from gamerec.ai.formats import Product, Review, Taste, TasteProfile
from gamerec.ai.llm import Reply

CATALOG = {
    p.product_id: p
    for p in [
        Product("g1", "Kart Party", "Race with friends on one screen.", platforms=("Nintendo Switch",), price=29.99),
        Product("g2", "Night House", "A horror game.", platforms=("PlayStation 4",), price=19.99),
        Product("g3", "Quiet Farm", "Calm days on a farm.", platforms=("Nintendo Switch", "PC"), price=30.0),
        Product("g4", "Farm Wheel Controller", "", "A wheel for racing.", platforms=("PC",), price=None),
        Product("g5", "Space Race Party Kart", "Fast.", platforms=(), price=59.99),
    ]
}


def review(review_id="r1", user="u1", product="g1", rating=5.0, text="Great with friends.", time=100, title=""):
    return Review(review_id, user, product, rating, title, text, time)


def profile(*tastes, status="ok", user="u1"):
    """profile("co-op", "-horror"): a leading minus makes a dislike."""
    made = [Taste(t.lstrip("-"), "dislikes" if t[0] == "-" else "likes", "r1", "q") for t in tastes]
    return TasteProfile(user, 1000, status, tuple(made))


def reply(data, stop_reason="end_turn", tokens=(100, 10)):
    return Reply(data, stop_reason, *tokens)


def say(words):
    return SimpleNamespace(type="text", text=words)


def use(name, tool_id="t1", **arguments):
    return SimpleNamespace(type="tool_use", id=tool_id, name=name, input=arguments)


def turn(stop_reason, *content):
    usage = SimpleNamespace(input_tokens=100, output_tokens=10)
    return SimpleNamespace(stop_reason=stop_reason, content=list(content), usage=usage)


class ScriptedLLM:
    """Returns fixed replies one after another and remembers what we sent. If a reply is an Exception, it raises it."""

    model = "scripted"

    def __init__(self, *steps):
        self.steps, self.prompts, self.conversations, self.systems, self.tools = list(steps), [], [], [], []

    def _next(self):
        step = self.steps.pop(0)
        if isinstance(step, Exception):
            raise step
        return step

    def ask(self, system, prompt, schema):
        self.systems.append(system)
        self.prompts.append(prompt)
        return self._next()

    def respond(self, system, messages, tools):
        self.systems.append(system)
        self.conversations.append(list(messages))
        self.tools.append(tools)
        return self._next()
