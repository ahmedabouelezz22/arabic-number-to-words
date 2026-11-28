import unittest

from arabic_number_to_words import tafqit, to_words


class WordsTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(to_words(0), "صفر")

    def test_ones(self):
        self.assertEqual(to_words(1), "واحد")
        self.assertEqual(to_words(9), "تسعة")

    def test_teens(self):
        self.assertEqual(to_words(11), "أحد عشر")
        self.assertEqual(to_words(12), "اثنا عشر")
        self.assertEqual(to_words(19), "تسعة عشر")

    def test_tens(self):
        self.assertEqual(to_words(20), "عشرون")
        self.assertEqual(to_words(21), "واحد وعشرون")
        self.assertEqual(to_words(99), "تسعة وتسعون")

    def test_hundreds(self):
        self.assertEqual(to_words(100), "مائة")
        self.assertEqual(to_words(200), "مائتان")
        self.assertEqual(to_words(300), "ثلاثمائة")
        self.assertEqual(to_words(999), "تسعمائة وتسعة وتسعون")

    def test_thousands(self):
        self.assertEqual(to_words(1000), "ألف")
        self.assertEqual(to_words(2000), "ألفان")
        self.assertEqual(to_words(3000), "ثلاثة آلاف")
        self.assertEqual(to_words(11000), "أحد عشر ألفاً")
        self.assertEqual(to_words(1234), "ألف ومائتان وأربعة وثلاثون")

    def test_millions(self):
        self.assertEqual(to_words(1_000_000), "مليون")
        self.assertEqual(to_words(2_000_000), "مليونان")
        self.assertEqual(to_words(5_000_000), "خمسة ملايين")
        self.assertEqual(to_words(1_000_000_000), "مليار")

    def test_mixed(self):
        self.assertEqual(to_words(1_234_567),
                         "مليون ومائتان وأربعة وثلاثون ألفاً وخمسمائة وسبعة وستون")

    def test_negative(self):
        self.assertEqual(to_words(-5), "سالب خمسة")

    def test_rejects_non_int(self):
        with self.assertRaises(TypeError):
            to_words(1.5)

    def test_rejects_huge(self):
        with self.assertRaises(ValueError):
            to_words(1_000_000_000_000)


class TafqitTests(unittest.TestCase):
    def test_whole_pounds(self):
        self.assertEqual(tafqit(1234, "EGP"),
                         "فقط ألف ومائتان وأربعة وثلاثون جنيهاً لا غير")

    def test_with_piastres(self):
        self.assertEqual(tafqit(1234.5, "EGP"),
                         "فقط ألف ومائتان وأربعة وثلاثون جنيهاً وخمسون قرشاً لا غير")

    def test_one_pound(self):
        self.assertEqual(tafqit(1, "EGP"), "فقط جنيه لا غير")

    def test_two_pounds(self):
        self.assertEqual(tafqit(2, "EGP"), "فقط جنيهان لا غير")

    def test_small_plural(self):
        self.assertEqual(tafqit(5, "EGP"), "فقط خمسة جنيهات لا غير")

    def test_piastre_pair(self):
        self.assertEqual(tafqit(10.25, "EGP"), "فقط عشرة جنيهات وخمسة وعشرون قرشاً لا غير")

    def test_rounding_to_piastres(self):
        self.assertEqual(tafqit(10.999, "EGP"), "فقط أحد عشر جنيهاً لا غير")

    def test_zero(self):
        self.assertEqual(tafqit(0, "EGP"), "فقط صفر لا غير")

    def test_other_currency(self):
        self.assertIn("ريالاً", tafqit(1234, "SAR"))

    def test_unknown_currency(self):
        with self.assertRaises(ValueError):
            tafqit(1, "XYZ")

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            tafqit(-1, "EGP")


if __name__ == "__main__":
    unittest.main()
