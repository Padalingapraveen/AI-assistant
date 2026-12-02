
import unittest

from config.content_data import CONTENT_BANK

from features.content import (
    get_random_content,
    get_random_quote,
    get_random_joke,
    get_random_fact,
    get_favorite_category,
)


class TestContent(unittest.TestCase):

    def setUp(self):
        self.bags = {}
        self.last = {}

    def test_quote(self):
        value = get_random_quote(self.bags, self.last)
        self.assertIn(value, CONTENT_BANK["quote"])

    def test_joke(self):
        value = get_random_joke(self.bags, self.last)
        self.assertIn(value, CONTENT_BANK["joke"])

    def test_fact(self):
        value = get_random_fact(self.bags, self.last)
        self.assertIn(value, CONTENT_BANK["fact"])

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            get_random_content(
                "invalid", self.bags, self.last
            )

    def test_no_repetition_in_cycle(self):
        size = len(CONTENT_BANK["joke"])

        values = [
            get_random_joke(self.bags, self.last)
            for _ in range(size)
        ]

        self.assertEqual(len(set(values)), size)

    def test_complete_cycle(self):
        size = len(CONTENT_BANK["quote"])

        values = [
            get_random_quote(self.bags, self.last)
            for _ in range(size)
        ]

        self.assertEqual(
            set(values),
            set(CONTENT_BANK["quote"]),
        )

    def test_refill(self):
        size = len(CONTENT_BANK["fact"])

        for _ in range(size):
            get_random_fact(self.bags, self.last)

        self.assertEqual(len(self.bags["fact"]), 0)

        get_random_fact(self.bags, self.last)

        self.assertEqual(
            len(self.bags["fact"]),
            size - 1,
        )

    def test_no_boundary_repetition(self):
        size = len(CONTENT_BANK["joke"])

        values = [
            get_random_joke(self.bags, self.last)
            for _ in range(size * 5)
        ]

        for previous, current in zip(
            values, values[1:]
        ):
            self.assertNotEqual(previous, current)

    def test_independent_categories(self):
        get_random_joke(self.bags, self.last)

        self.assertNotIn("quote", self.bags)

        get_random_quote(self.bags, self.last)

        self.assertIn("joke", self.bags)
        self.assertIn("quote", self.bags)

    def test_last_content_tracking(self):
        value = get_random_fact(
            self.bags, self.last
        )

        self.assertEqual(self.last["fact"], value)

    def test_favorite_category(self):
        self.assertEqual(
            get_favorite_category({
                "joke": 5,
                "quote": 2,
                "fact": 1,
            }),
            "joke",
        )

    def test_empty_preference(self):
        self.assertIsNone(
            get_favorite_category({})
        )

    def test_tied_preference(self):
        self.assertIsNone(
            get_favorite_category({
                "quote": 3,
                "joke": 3,
            })
        )

    def test_content_bank_unique(self):
        for category, values in CONTENT_BANK.items():

            with self.subTest(category=category):

                self.assertEqual(
                    len(values),
                    len(set(values)),
                )

    def test_source_not_modified(self):
        original = CONTENT_BANK["joke"]

        get_random_joke(self.bags, self.last)

        self.assertEqual(
            CONTENT_BANK["joke"], original
        )


if __name__ == "__main__":
    unittest.main()
