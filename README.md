# llm-cost-estimator

A dependency-free CLI to estimate token counts and inference cost for prompts —
sized for local and hosted LLMs alike.

## Features

- **Token estimation** without pulling in a full tokenizer: uses the standard
  `4 chars ≈ 1 token` English heuristic, with CJK characters counted as roughly
  1 token each (a closer fit for Chinese/Japanese/Korean text).
- **Cost estimation** from per-million-token rates.
- **Zero dependencies** — Python standard library only.

## Install

```bash
pip install -e .
```

## Usage

```bash
# token count only
llmcost -t "Hello world, this is a test prompt."

# read from a file
llmcost -f prompt.txt

# with cost, at $0.15 per 1M tokens
llmcost -t "Hello world" --price 0.15
```

Library usage:

```python
from cost_estimator.tokens import estimate_tokens
from cost_estimator.pricing import cost

n = estimate_tokens("你好世界")
print(n)                    # 4
print(cost(n, 0.15))        # 6e-07
```

## Layout

```
cost_estimator/
  __init__.py   # version
  tokens.py     # estimate_tokens (mixed-language heuristic)
  pricing.py    # cost / format_cost
  cli.py        # llmcost command-line interface
tests/
  test_tokens.py
```

## Limitations

Token counts are **estimates**. Exact counts require the model's own tokenizer;
this tool intentionally avoids heavyweight deps. It's accurate enough for
ballpark budgeting and cost planning.

## License

MIT