"""Command line: python -m arabic_number_to_words 1234.50 --currency EGP"""

from __future__ import annotations

import argparse

from .words import CURRENCIES, tafqit, to_words


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="arabic-number-to-words",
        description="Write numbers in Arabic words (تفقيط).",
    )
    parser.add_argument("number", help="a number, e.g. 1234 or 1234.50")
    parser.add_argument("--currency", choices=sorted(CURRENCIES), default=None,
                        help="write it as money in this currency")
    parser.add_argument("--no-suffix", action="store_true", help="leave out 'لا غير'")
    args = parser.parse_args(argv)

    raw = args.number.replace(",", "").strip()
    if args.currency:
        print(tafqit(float(raw), args.currency, suffix="" if args.no_suffix else "لا غير"))
        return 0
    if "." in raw:
        print("error: pass --currency to write a decimal amount", flush=True)
        return 2
    print(to_words(int(raw)))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
