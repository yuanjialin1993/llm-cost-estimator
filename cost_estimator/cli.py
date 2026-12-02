"""Command-line interface for estimating prompt token cost."""
import argparse
import sys

from .tokens import estimate_tokens
from .pricing import cost, format_cost


def main() -> None:
    p = argparse.ArgumentParser(
        prog="llmcost",
        description="Estimate token count and inference cost for a prompt.",
    )
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--text", "-t", help="prompt text")
    g.add_argument("--file", "-f", help="read prompt from a file")

    p.add_argument("--price", type=float, default=0.0,
                   help="price per 1M tokens (e.g. 0.15). Default 0 = tokens only.")
    p.add_argument("--currency", default="$", help="currency symbol")
    args = p.parse_args()

    if args.file:
        try:
            text = open(args.file, encoding="utf-8").read()
        except OSError as e:
            print(f"error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        text = args.text

    n = estimate_tokens(text)
    print(f"estimate: {n} tokens ({len(text)} chars)")
    if args.price > 0:
        c = cost(n, args.price)
        print(f"cost: {format_cost(c, args.currency)}")


if __name__ == "__main__":
    main()
