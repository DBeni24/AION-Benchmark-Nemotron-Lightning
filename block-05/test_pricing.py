import unittest
from decimal import Decimal as D
from pricing import quote


class TestQuote(unittest.TestCase):
    def test_basic_normal(self):
        """Normal usage: 100 input, 50 output, no cached"""
        result = quote(100, 50)
        expected = (100 - 0) * D('0.00003') + 0 * D('0.0000006') + 50 * D('0.00012')
        self.assertEqual(result, expected)

    def test_with_cached(self):
        """With cached tokens: 100 input, 30 cached, 50 output"""
        result = quote(100, 50, 30)
        expected = (100 - 30) * D('0.00003') + 30 * D('0.0000006') + 50 * D('0.00012')
        self.assertEqual(result, expected)

    def test_zero_tokens(self):
        """Zero tokens for all arguments"""
        result = quote(0, 0, 0)
        self.assertEqual(result, D('0'))

    def test_only_output(self):
        """Only output tokens, no input or cached"""
        result = quote(0, 100)
        expected = 0 * D('0.00003') + 0 * D('0.0000006') + 100 * D('0.00012')
        self.assertEqual(result, expected)

    def test_all_cached(self):
        """All tokens are cached, no new input"""
        result = quote(100, 0, 100)
        expected = (100 - 100) * D('0.00003') + 100 * D('0.0000006') + 0 * D('0.00012')
        self.assertEqual(result, expected)

    def test_bool_not_allowed(self):
        """Boolean values should raise ValueError"""
        with self.assertRaises(ValueError):
            quote(True, 100)
        with self.assertRaises(ValueError):
            quote(100, True)
        with self.assertRaises(ValueError):
            quote(100, 100, True)

    def test_negative_not_allowed(self):
        """Negative values should raise ValueError"""
        with self.assertRaises(ValueError):
            quote(-1, 100)
        with self.assertRaises(ValueError):
            quote(100, -1)
        with self.assertRaises(ValueError):
            quote(100, 100, -1)

    def test_cached_gt_input(self):
        """Cached tokens greater than input should raise ValueError"""
        with self.assertRaises(ValueError):
            quote(50, 100, 60)

    def test_invalid_type_float(self):
        """Float values should raise ValueError"""
        with self.assertRaises(ValueError):
            quote(1.5, 100)
        with self.assertRaises(ValueError):
            quote(100, 1.5)
        with self.assertRaises(ValueError):
            quote(100, 100, 1.5)

    def test_invalid_type_string(self):
        """String values should raise ValueError"""
        with self.assertRaises(ValueError):
            quote("100", 50)
        with self.assertRaises(ValueError):
            quote(100, "50")
        with self.assertRaises(ValueError):
            quote(100, 100, "0")

    def test_deterministic_result(self):
        """Same inputs should always produce same result"""
        result1 = quote(200, 100, 20)
        result2 = quote(200, 100, 20)
        self.assertEqual(result1, result2)

    def test_decimal_return_type(self):
        """Result should be Decimal"""
        result = quote(100, 50)
        self.assertIsInstance(result, type(D('0')))

    def test_cost_calculation(self):
        """Verify the cost calculation is correct"""
        result = quote(100, 50, 20)
        self.assertEqual(result, D('0.008412'))

    def test_edge_case_large_numbers(self):
        """Large token counts"""
        result = quote(100000, 50000, 10000)
        expected = (100000 - 10000) * D('0.00003') + 10000 * D('0.0000006') + 50000 * D('0.00012')
        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()