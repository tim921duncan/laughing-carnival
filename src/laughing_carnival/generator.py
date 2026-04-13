"""Core generation helpers."""

from __future__ import annotations

import random
from typing import Any

from .data import ADJECTIVES, NOUNS, ROLES, TAGLINES, TITLES


def _normalize_theme(theme: str | None) -> str | None:
    if theme is None:
        return None
    cleaned = theme.strip()
    return cleaned.title() if cleaned else None


def create_act(theme: str | None = None, seed: int | None = None) -> dict[str, Any]:
    """Create a single carnival act description."""
    rng = random.Random(seed)
    normalized_theme = _normalize_theme(theme)
    adjective = normalized_theme or rng.choice(ADJECTIVES)

    return {
        "name": f"{rng.choice(TITLES)} {adjective} {rng.choice(NOUNS)}",
        "role": rng.choice(ROLES),
        "tagline": rng.choice(TAGLINES),
    }


def create_lineup(
    count: int = 3, theme: str | None = None, seed: int | None = None
) -> list[dict[str, Any]]:
    """Create a lineup of carnival acts."""
    if count < 1:
        raise ValueError("count must be at least 1")

    rng = random.Random(seed)
    return [create_act(theme=theme, seed=rng.randint(0, 10_000)) for _ in range(count)]

