"""Token estimation heuristics.

Accurate tokenization requires the model's own tokenizer; without
dependencies we approximate using the well-known "4 chars ~= 1 token"
English heuristic, with a correction for CJK characters (roughly
1 char ~= 1 token for Chinese/Japanese/Korean).
"""


def estimate_tokens(text: str) -> int:
    """Estimate token count for a mixed-language string.

    CJK characters are counted as roughly one token each; the remaining
    characters are counted at ~4 chars per token, closly matching the
    common English approximation.
    """
    cjk = sum(1 for ch in text if _is_cjk(ch))
    rest = len(text) - cjk
    # account for whitespace-only collapses trivially; keep it simple
    rest_tokens = rest / 4.0
    return int(cjk + rest_tokens)


def _is_cjk(ch: str) -> bool:
    o = ord(ch)
    return (
        0x4E00 <= o <= 0x9FFF    # CJK Unified Ideographs
        or 0x3400 <= o <= 0x4DBF  # CJK Extension A
        or 0x20000 <= o <= 0x2A6DF  # CJK Extension B
        or 0x3040 <= o <= 0x30FF  # Hiragana + Katakana
        or 0xAC00 <= o <= 0xD7AF  # Hangul
        or 0xFF00 <= o <= 0xFFEF  # Full-width forms / punctuation
    )
