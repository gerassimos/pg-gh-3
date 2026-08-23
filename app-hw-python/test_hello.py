import unittest

from hello import filter_even_numbers


class TestFilterEvenNumbers(unittest.TestCase):
    def test_mixed_list(self):
        self.assertEqual(filter_even_numbers([1, 2, 3, 4, 5]), [2, 4])

    def test_empty_list(self):
        self.assertEqual(filter_even_numbers([]), [])

    def test_no_even_numbers(self):
        self.assertEqual(filter_even_numbers([1, 3, 5, 7]), [])

    def test_all_even_numbers(self):
        self.assertEqual(filter_even_numbers([2, 4, 6]), [2, 4, 6])

    def test_negative_and_zero(self):
        self.assertEqual(filter_even_numbers([-4, -3, 0, 1]), [-4, 0])


if __name__ == "__main__":
    unittest.main()
