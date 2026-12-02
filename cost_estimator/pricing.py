"""Pricing helpers: token counts -> cost, from per-million-token rates."""


def cost(tokens: int, price_per_million: float) -> float:
    """Compute cost in the pricing currency (often USD).

    price_per_million is the model's listed price per 1M tokens.
    """
    price_per_token = price_per_million / 1_000_000
    return tokens * price_per_token


def format_cost(value: float, currency: str = "$") -> str:
    """Format a cost value readably."""
    return f"{currency}{value:.6f}"
