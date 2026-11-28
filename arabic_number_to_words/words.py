"""Arabic number-to-words, the way it is written in Egyptian contracts."""

from __future__ import annotations

ONES = ["", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة"]
TEENS = ["عشرة", "أحد عشر", "اثنا عشر", "ثلاثة عشر", "أربعة عشر", "خمسة عشر",
         "ستة عشر", "سبعة عشر", "ثمانية عشر", "تسعة عشر"]
TENS = ["", "عشرة", "عشرون", "ثلاثون", "أربعون", "خمسون", "ستون", "سبعون",
        "ثمانون", "تسعون"]
HUNDREDS = ["", "مائة", "مائتان", "ثلاثمائة", "أربعمائة", "خمسمائة", "ستمائة",
            "سبعمائة", "ثمانمائة", "تسعمائة"]

# (singular, dual, plural 3-10, singular for 11+)
SCALES = [
    ("", "", "", ""),
    ("ألف", "ألفان", "آلاف", "ألفاً"),
    ("مليون", "مليونان", "ملايين", "مليوناً"),
    ("مليار", "ملياران", "مليارات", "ملياراً"),
]

CURRENCIES = {
    "EGP": ("جنيه", "جنيهان", "جنيهات", "جنيهاً", "قرش", "قرشان", "قروش", "قرشاً"),
    "SAR": ("ريال", "ريالان", "ريالات", "ريالاً", "هللة", "هللتان", "هللات", "هللة"),
    "USD": ("دولار", "دولاران", "دولارات", "دولاراً", "سنت", "سنتان", "سنتات", "سنتاً"),
    "AED": ("درهم", "درهمان", "دراهم", "درهماً", "فلس", "فلسان", "فلوس", "فلساً"),
}

MAX_VALUE = 999_999_999_999


def _below_thousand(number: int) -> str:
    parts: list[str] = []
    hundreds, rest = divmod(number, 100)
    if hundreds:
        parts.append(HUNDREDS[hundreds])
    if rest:
        if rest < 10:
            parts.append(ONES[rest])
        elif rest < 20:
            parts.append(TEENS[rest - 10])
        else:
            tens, ones = divmod(rest, 10)
            parts.append(f"{ONES[ones]} و{TENS[tens]}" if ones else TENS[tens])
    return " و".join(parts)


def _scaled(group: int, scale: int) -> str:
    """One group of three digits with its scale name."""
    if group == 0:
        return ""
    if scale == 0:
        return _below_thousand(group)
    singular, dual, plural, many = SCALES[scale]
    if group == 1:
        return singular
    if group == 2:
        return dual
    if 3 <= group <= 10:
        return f"{_below_thousand(group)} {plural}"
    return f"{_below_thousand(group)} {many}"


def to_words(number: int) -> str:
    """Write an integer in Arabic words. Negative numbers are prefixed with 'سالب'."""
    if not isinstance(number, int):
        raise TypeError("number must be an int")
    if abs(number) > MAX_VALUE:
        raise ValueError(f"number is too large (max {MAX_VALUE})")
    if number == 0:
        return "صفر"
    sign = "سالب " if number < 0 else ""
    remaining = abs(number)
    groups: list[int] = []
    while remaining:
        remaining, group = divmod(remaining, 1000)
        groups.append(group)
    parts: list[str] = []
    for scale in range(len(groups) - 1, -1, -1):
        piece = _scaled(groups[scale], scale)
        if piece:
            parts.append(piece)
    return sign + " و".join(parts)


def _minor_words(amount: int, minor_singular: str, minor_dual: str,
                 minor_plural: str, minor_accusative: str) -> str:
    if amount == 1:
        return minor_singular
    if amount == 2:
        return minor_dual
    if 3 <= amount <= 10:
        return f"{_below_thousand(amount)} {minor_plural}"
    return f"{_below_thousand(amount)} {minor_accusative}"


def tafqit(amount: float | int, currency: str = "EGP", *, prefix: str = "فقط",
           suffix: str = "لا غير") -> str:
    """Write a money amount in words, the way it appears on a cheque.

    tafqit(1234.5, "EGP") ->
    'فقط ألف ومائتان وأربعة وثلاثون جنيهاً وخمسون قرشاً لا غير'
    """
    if currency not in CURRENCIES:
        raise ValueError(f"unknown currency: {currency!r} (known: {', '.join(sorted(CURRENCIES))})")
    if amount < 0:
        raise ValueError("amount must not be negative")
    major_singular, major_dual, major_plural, major_accusative, minor_singular, \
        minor_dual, minor_plural, minor_accusative = CURRENCIES[currency]

    total_minor = int(round(float(amount) * 100))
    major, minor = divmod(total_minor, 100)

    parts: list[str] = []
    if major == 0 and minor == 0:
        parts.append("صفر")
    if major:
        if major == 1:
            parts.append(major_singular)
        elif major == 2:
            parts.append(major_dual)
        elif 3 <= major <= 10:
            parts.append(f"{to_words(major)} {major_plural}")
        else:
            parts.append(f"{to_words(major)} {major_accusative}")
    if minor:
        parts.append(_minor_words(minor, minor_singular, minor_dual,
                                  minor_plural, minor_accusative))

    body = " و".join(parts)
    return " ".join(piece for piece in (prefix, body, suffix) if piece)
