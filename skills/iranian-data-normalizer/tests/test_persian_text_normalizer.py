import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "persian_text_normalizer.py"
SPEC = importlib.util.spec_from_file_location("persian_text_normalizer", SCRIPT)
NORMALIZER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(NORMALIZER)


class PersianTextNormalizerTests(unittest.TestCase):
    def test_digits_and_joiner(self):
        source = "۰۰۹۸ ٠١٢۳ می‌روم"
        self.assertEqual(NORMALIZER.normalize_digits(source, "ascii"), "0098 0123 می‌روم")
        self.assertEqual(NORMALIZER.normalize_digits(source, "persian"), "۰۰۹۸ ۰۱۲۳ می‌روم")

    def test_letter_changes_are_explicit(self):
        source = "يک کد IR12"
        self.assertEqual(NORMALIZER.normalize_persian_letters(source), "یک کد IR12")

    def test_fixed_format_preserves_leading_zero(self):
        self.assertTrue(NORMALIZER.validate_fixed_digit_format("۰۰۱۲۳۴۵۶۷۸", 10))
        self.assertFalse(NORMALIZER.validate_fixed_digit_format("123", 10))

    def test_phone_prefix_normalization_does_not_claim_validity(self):
        self.assertEqual(NORMALIZER.normalize_iranian_phone("+98 912-123-4567"), "09121234567")
        self.assertEqual(NORMALIZER.normalize_iranian_phone("0098 912 123 4567"), "09121234567")
        self.assertIsNone(NORMALIZER.normalize_iranian_phone("+1 202 555 0100"))

    def test_synthetic_iban_mod97(self):
        country, bban = "IR", "0000000000000000000000"
        check = NORMALIZER.make_iban_check_digits(country, bban)
        synthetic = country + check + bban
        self.assertTrue(NORMALIZER.iban_checksum_valid(synthetic))
        self.assertFalse(NORMALIZER.iban_checksum_valid(synthetic[:-1] + "1"))

    def test_generic_luhn_helper(self):
        prefix = "123456789012"
        value = prefix + NORMALIZER.luhn_check_digit(prefix)
        self.assertTrue(NORMALIZER.luhn_valid(value))
        self.assertFalse(NORMALIZER.luhn_valid(value[:-1] + str((int(value[-1]) + 1) % 10)))


if __name__ == "__main__":
    unittest.main()
