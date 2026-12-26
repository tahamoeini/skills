#!/usr/bin/env python3
"""Conservative Persian digit/letter normalization and syntactic check helpers.

No function establishes identity, ownership, account existence or current validity.
"""
from __future__ import annotations

import argparse
import sys
from typing import Optional

PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
ASCII_DIGITS = "0123456789"
DIGIT_TO_ASCII = {ord(ch): ASCII_DIGITS[i] for i, ch in enumerate(PERSIAN_DIGITS)}
DIGIT_TO_ASCII.update({ord(ch): ASCII_DIGITS[i] for i, ch in enumerate(ARABIC_DIGITS)})
PERSIAN_LETTER_MAP = str.maketrans({"ي": "ی", "ك": "ک"})


def normalize_digits(value: str, target: str = "preserve") -> str:
    """Convert recognized Persian/Arabic digits; preserve all other characters."""
    if target not in {"preserve", "ascii", "persian"}:
        raise ValueError("target must be preserve, ascii, or persian")
    if target == "preserve":
        return value
    ascii_value = value.translate(DIGIT_TO_ASCII)
    if target == "ascii":
        return ascii_value
    return ascii_value.translate(str.maketrans(ASCII_DIGITS, PERSIAN_DIGITS))


def normalize_persian_letters(value: str) -> str:
    """Map Arabic yeh/kaf variants in prose only; caller must protect identifiers."""
    return value.translate(PERSIAN_LETTER_MAP)


def _ascii_digits(value: str) -> str:
    return normalize_digits(value, "ascii")


def validate_fixed_digit_format(value: str, length: int) -> bool:
    """Check only that a value has the requested digit count; not assignment or identity."""
    digits = _ascii_digits(value)
    return length > 0 and len(digits) == length and digits.isascii() and digits.isdigit()


def normalize_iranian_phone(value: str) -> Optional[str]:
    """Normalize common visual separators and +98/0098 prefix; do not prove assignment."""
    digits = _ascii_digits(value)
    if value.strip().startswith("+"):
        compact = "".join(ch for ch in digits if ch not in " -().")
        if compact.startswith("+"):
            compact = compact[1:]
        if not compact.startswith("98") or compact.startswith("980"):
            return None
        return "0" + compact[2:]
    compact = "".join(ch for ch in digits if ch not in " -().")
    if compact.startswith("0098") and len(compact) > 4 and compact[4] != "0":
        return "0" + compact[4:]
    return compact if compact and compact.isdigit() else None


def _mod97_alphanumeric(value: str) -> Optional[int]:
    remainder = 0
    for char in value:
        if "0" <= char <= "9":
            remainder = (remainder * 10 + ord(char) - ord("0")) % 97
        elif "A" <= char <= "Z":
            number = ord(char) - ord("A") + 10
            for digit in str(number):
                remainder = (remainder * 10 + ord(digit) - ord("0")) % 97
        else:
            return None
    return remainder


def _iban_remainder(iban: str) -> Optional[int]:
    if len(iban) < 5 or not iban[:2].isalpha() or not iban[2:4].isdigit():
        return None
    return _mod97_alphanumeric(iban[4:] + iban[:4])


def normalize_iban(value: str) -> str:
    """Remove ASCII spaces, uppercase Latin letters and normalize Persian/Arabic digits."""
    return _ascii_digits(value).replace(" ", "").replace("-", "").upper()


def iban_checksum_valid(value: str, expected_length: Optional[int] = None) -> bool:
    """Check generic IBAN mod-97 checksum; country length is checked only if supplied."""
    iban = normalize_iban(value)
    if expected_length is not None and len(iban) != expected_length:
        return False
    return _iban_remainder(iban) == 1


def make_iban_check_digits(country_code: str, bban: str) -> str:
    """Create synthetic mod-97 check digits for tests; does not create an issued account."""
    country = country_code.upper()
    if len(country) != 2 or not country.isalpha() or not bban.isalnum():
        raise ValueError("country_code must be two letters and bban must be alphanumeric")
    remainder = _mod97_alphanumeric(bban.upper() + country + "00")
    if remainder is None:
        raise ValueError("bban contains unsupported characters")
    return f"{98 - remainder:02d}"


def luhn_valid(value: str) -> bool:
    """Check a generic 12-19 digit Luhn checksum, not issuer or account validity."""
    digits = _ascii_digits(value)
    if not (12 <= len(digits) <= 19 and digits.isascii() and digits.isdigit()):
        return False
    total = 0
    parity = len(digits) % 2
    for index, char in enumerate(digits):
        number = ord(char) - ord("0")
        if index % 2 == parity:
            number *= 2
            if number > 9:
                number -= 9
        total += number
    return total % 10 == 0


def luhn_check_digit(prefix: str) -> str:
    """Compute one check digit for a synthetic numeric prefix."""
    digits = _ascii_digits(prefix)
    if not digits or not digits.isdigit():
        raise ValueError("prefix must contain only digits")
    for candidate in range(10):
        if luhn_valid(digits + str(candidate)):
            return str(candidate)
    raise AssertionError("unreachable")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--digits", choices=("preserve", "ascii", "persian"), default="preserve")
    parser.add_argument("--persian-letters", action="store_true", help="normalize yeh/kaf in human-language prose only")
    args = parser.parse_args()
    text = sys.stdin.read()
    result = normalize_digits(text, args.digits)
    if args.persian_letters:
        result = normalize_persian_letters(result)
    sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
