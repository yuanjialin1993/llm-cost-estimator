from cost_estimator.tokens import estimate_tokens
from cost_estimator.pricing import cost


def test_estimate_english():
    # "Hello world" = 11 chars -> ~2.75 -> int 2
    assert estimate_tokens("Hello world") == 2


def test_estimate_cjk_counts_one_per_char():
    # 5 CJK chars -> ~5 tokens
    assert estimate_tokens("你好世界啊") == 5


def test_cost_scales_linearly():
    assert cost(1_000_000, 0.15) == 0.15
    assert abs(cost(500_000, 0.15) - 0.075) < 1e-9


def test_empty():
    assert estimate_tokens("") == 0


def test_fullwidth_punctuation_counts_as_cjk():
    # 5 CJK + 1 full-width comma -> 6 tokens
    assert estimate_tokens("你好世界啊，") == 6
