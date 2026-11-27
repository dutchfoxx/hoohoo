"""Group questions that ask the same thing about a different subject.

`family` stops a round repeating one fact (the capital of France, and which
country has Paris as its capital). It does not stop three ISO codes, or three
atomic numbers, because each of those is a different fact. A subtype is the
question shape. The dealer spends each shape once before it repeats any.
"""

from __future__ import annotations

import re
from collections import defaultdict

# Interrogative glue. A stem must contain a word from outside this set, so
# "what is the *" is not a subtype and "who wrote *" is.
FUNCTION = {
    "what", "which", "who", "whom", "whose", "where", "when", "why", "how",
    "is", "are", "was", "were", "the", "a", "an", "do", "does", "did", "of",
    "in", "on", "for", "to", "from", "with", "by", "and", "or", "many", "much",
    "has", "have", "had", "that", "this", "these", "those", "its", "it", "be",
    "been", "being", "into", "over", "under", "as", "at", "than", "then",
    "there", "their", "your", "you", "one", "not", "no", "if", "can", "could",
    "would", "should", "about", "between", "among", "per", "via", "after",
    "before", "during", "out", "up", "down", "off", "so", "our", "my", "me",
    "we", "they", "them", "his", "her", "she", "he", "i", "name", "called",
    "call",
}

# Only articles and place-name glue. Verbs stay put: "which country has" must
# not collapse into every question that starts "which country".
MODIFIERS = {
    "the", "a", "an", "of", "and", "saint", "st", "south", "north", "new",
    "united", "east", "west", "upper", "lower", "great",
}

TOKEN = re.compile(r"[a-z0-9]+(?:'[a-z]+)?", re.I)

# Same drill asked forwards and backwards, or with a different last noun.
CANONICAL = (
    ("element-symbol", ("chemical symbol",)),
    ("element-atomic", ("atomic number",)),
    ("geo-iso", ("iso country code",)),
    ("capital", ("capital",)),
    ("year", ("in which year",)),
)


def words_of(prompt: str) -> list[str]:
    return TOKEN.findall(prompt.casefold())


def _content(tokens: tuple[str, ...] | list[str]) -> bool:
    return any(token not in FUNCTION for token in tokens)


def canonical(frame: str) -> str:
    for name, needles in CANONICAL:
        if any(needle in frame for needle in needles):
            return name
    return frame


def assign_subtypes(questions: list[dict]) -> None:
    """Set `subtype` on questions that share a stem with at least two others."""
    parsed = [words_of(question["prompt"]) for question in questions]
    buckets: dict[tuple[str, ...], list[int]] = defaultdict(list)
    for index, tokens in enumerate(parsed):
        for length in range(2, len(tokens)):
            prefix = tuple(tokens[:length])
            if _content(prefix):
                buckets[prefix + ("*",)].append(index)
    good = {key: hits for key, hits in buckets.items() if len(hits) >= 3}

    for index, tokens in enumerate(parsed):
        question = questions[index]
        if not question.get("subtype"):
            key = _stem(tokens, good)
            if key:
                question["subtype"] = canonical(" ".join(key))
        # The subject sits in the middle of a reverse prompt ("which country
        # has Paris as its capital"), so the shared stem never sees the word
        # "capital". Fold those into the same shape as the forward question.
        prompt = question["prompt"].casefold()
        if (
            prompt.startswith("what is the capital of")
            or "as its capital" in prompt
            or "among its capitals" in prompt
        ):
            question["subtype"] = "capital"
        elif "chemical symbol" in prompt:
            question["subtype"] = "element-symbol"
        elif prompt.startswith("what is the atomic number of"):
            question["subtype"] = "element-atomic"
        elif "iso country code" in prompt:
            question["subtype"] = "geo-iso"


def _stem(tokens: list[str], good: dict[tuple[str, ...], list[int]]) -> tuple[str, ...] | None:
    key = None
    for length in range(len(tokens) - 1, 1, -1):
        prefix = tuple(tokens[:length])
        candidate = prefix + ("*",)
        if candidate in good and _content(prefix):
            key = candidate
            break
    if key is None:
        return None

    prefix = list(key[:-1])
    # "Who directed The Matrix Revolutions" first looks like its own stem, then
    # like "who directed the *". Strip that article only after the rare title
    # word is gone, and repeat so both passes can see the shorter stem.
    changed = True
    while changed:
        changed = False
        while len(prefix) > 2 and prefix[-1] in MODIFIERS:
            shorter = tuple(prefix[:-1]) + ("*",)
            if shorter in good and _content(prefix[:-1]):
                prefix.pop()
                changed = True
            else:
                break
        # "Who wrote Death in Venice" would otherwise be its own three-card stem.
        if len(prefix) > 2 and len(good[tuple(prefix) + ("*",)]) < 5 and prefix[-1] not in FUNCTION:
            shorter = tuple(prefix[:-1]) + ("*",)
            if shorter in good and len(good[shorter]) >= 15:
                prefix.pop()
                changed = True

    return tuple(prefix) + ("*",)
