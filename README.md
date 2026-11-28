# Arabic number to words (تفقيط)

Write a number, or a money amount, in Arabic words: the line that goes at the end of a contract, an invoice or a receipt.

Egyptian and Gulf contracts normally close with the amount written out in words, so the figure cannot be altered later. Doing that by hand is slow and easy to get wrong at the hundreds and thousands. This module does it with correct Arabic grammar for the numbers that matter in practice: dual forms, the 3–10 plural, hundreds, thousands and millions.

## What it does

- `to_words(2026)` → `ألفان وستة وعشرون`
- `tafqit(1234.50, "EGP")` → `فقط ألف ومائتان وأربعة وثلاثون جنيهاً وخمسون قرشاً لا غير`
- currencies: EGP (جنيه/قرش), SAR (ريال/هللة), AED (درهم/فلس), USD (دولار/سنت)
- handles the dual and plural agreement rules, and the fraction part as its own words
- `--no-suffix` drops the `لا غير` closing if your template already has it

## Install

```bash
pip install -e .
```

No dependencies; Python 3.9+.

## Use

```python
from arabic_number_to_words import to_words, tafqit

to_words(2026)                      # 'ألفان وستة وعشرون'
to_words(15)                        # 'خمسة عشر'
tafqit(1234.50)                     # EGP by default
tafqit(1234.50, "SAR")
tafqit(1000, "EGP", prefix="")      # no 'فقط' at the start
```

Command line:

```bash
arabic-number-to-words 2026
arabic-number-to-words 1234.50 --currency EGP
arabic-number-to-words 250000 --currency SAR --no-suffix
```

## Tests

```bash
python -m unittest discover -s tests -t .
```

22 tests, including the number ranges that trip people up: 11–99, hundreds, the dual (ألفان/مليونان), 3–10 plurals, and the minor currency units.

## Scope

- Whole numbers from 0 up; the amount is rounded to two decimals for money.
- It writes words, it does not parse them back, and it does not format dates or percentages.
- Grammar follows standard Arabic as used in Egyptian legal drafting. Regional or stylistic variants are not configurable.
- It is a text helper, not a legal or accounting control: check the written line against the figure once before signing anything.

## License

MIT © 2026 Ahmed Abou Elezz
