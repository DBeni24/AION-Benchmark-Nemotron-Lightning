import unittest
from decimal import Decimal
from ledger import summarize, to_csv


class TestSummarize(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(summarize([], '2024-01'), {})

    def test_basic_summary(self):
        rows = [
            {'id': '1', 'timestamp': '2024-01-15', 'provider': 'OpenAI', 'net_huf': '100', 'status': 'success'},
            {'id': '2', 'timestamp': '2024-01-16', 'provider': 'OpenAI', 'net_huf': '200', 'status': 'failed'},
            {'id': '3', 'timestamp': '2024-01-17', 'provider': 'Anthropic', 'net_huf': '150', 'status': 'success'},
        ]
        result = summarize(rows, '2024-01')
        self.assertEqual(result['OpenAI'], Decimal('381.00'))
        self.assertEqual(result['Anthropic'], Decimal('190.50'))

    def test_cancelled_excluded(self):
        rows = [
            {'id': '1', 'timestamp': '2024-01-15', 'provider': 'A', 'net_huf': '100', 'status': 'cancelled'},
        ]
        self.assertEqual(summarize(rows, '2024-01'), {})

    def test_month_filter(self):
        rows = [
            {'id': '1', 'timestamp': '2024-02-01', 'provider': 'A', 'net_huf': '100', 'status': 'success'},
        ]
        self.assertEqual(summarize(rows, '2024-01'), {})

    def test_dedup_first_occurrence(self):
        rows = [
            {'id': '1', 'timestamp': '2024-01-15', 'provider': 'A', 'net_huf': '100', 'status': 'success'},
            {'id': '1', 'timestamp': '2024-01-16', 'provider': 'A', 'net_huf': '999', 'status': 'success'},
        ]
        result = summarize(rows, '2024-01', vat=0)
        self.assertEqual(result['A'], Decimal('100.00'))

    def test_negative_net_raises(self):
        rows = [{'id': '1', 'timestamp': '2024-01-15', 'provider': 'A', 'net_huf': '-10', 'status': 'success'}]
        with self.assertRaises(ValueError):
            summarize(rows, '2024-01')

    def test_invalid_net_raises(self):
        rows = [{'id': '1', 'timestamp': '2024-01-15', 'provider': 'A', 'net_huf': 'abc', 'status': 'success'}]
        with self.assertRaises(ValueError):
            summarize(rows, '2024-01')

    def test_invalid_date_raises(self):
        rows = [{'id': '1', 'timestamp': 'bad-date', 'provider': 'A', 'net_huf': '10', 'status': 'success'}]
        with self.assertRaises(ValueError):
            summarize(rows, '2024-01')

    def test_missing_key_raises(self):
        rows = [{'id': '1', 'timestamp': '2024-01-15', 'provider': 'A', 'net_huf': '10'}]
        with self.assertRaises(ValueError):
            summarize(rows, '2024-01')

    def test_negative_vat_raises(self):
        with self.assertRaises(ValueError):
            summarize([], '2024-01', vat=-0.1)

    def test_round_half_up(self):
        rows = [{'id': '1', 'timestamp': '2024-01-15', 'provider': 'A', 'net_huf': '100.005', 'status': 'success'}]
        result = summarize(rows, '2024-01', vat=0)
        self.assertEqual(result['A'], Decimal('100.01'))

    def test_vat_non_negative_zero(self):
        rows = [{'id': '1', 'timestamp': '2024-01-15', 'provider': 'A', 'net_huf': '100', 'status': 'success'}]
        result = summarize(rows, '2024-01', vat=0)
        self.assertEqual(result['A'], Decimal('100.00'))


class TestToCsv(unittest.TestCase):
    def test_basic_csv(self):
        summary = {'OpenAI': Decimal('381.00'), 'Anthropic': Decimal('190.50')}
        csv_output = to_csv(summary)
        self.assertEqual(csv_output, 'provider,gross_huf\nAnthropic,190.50\nOpenAI,381.00\n')

    def test_empty_summary(self):
        self.assertEqual(to_csv({}), 'provider,gross_huf\n')

    def test_csv_quoting(self):
        summary = {'Provider, Inc.': Decimal('100.00')}
        csv_output = to_csv(summary)
        self.assertIn('"Provider, Inc."', csv_output)

    def test_lf_line_endings(self):
        summary = {'A': Decimal('100.00')}
        csv_output = to_csv(summary)
        self.assertNotIn('\r', csv_output)


if __name__ == '__main__':
    unittest.main()