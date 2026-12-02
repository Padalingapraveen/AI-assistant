import unittest

from datetime import datetime

from features.datetime_utils import (
    get_current_date,
    get_current_time,
    get_day_name,
)


class TestDateTime(unittest.TestCase):

    def setUp(self):
        self.now = datetime(
            2026, 12, 2, 14, 30, 45
        )

    def test_date_format(self):
        self.assertEqual(
            get_current_date(self.now),
            self.now.strftime("%A, %d %B %Y"),
        )

    def test_12_hour_format(self):
        self.assertEqual(
            get_current_time(False, self.now),
            self.now.strftime("%I:%M:%S %p"),
        )

    def test_24_hour_format(self):
        self.assertEqual(
            get_current_time(True, self.now),
            "14:30:45",
        )

    def test_day_name(self):
        self.assertEqual(
            get_day_name(self.now),
            self.now.strftime("%A"),
        )

    def test_midnight(self):
        now = datetime(2026, 12, 2, 0, 0, 0)

        self.assertEqual(
            get_current_time(True, now),
            "00:00:00",
        )

    def test_noon(self):
        now = datetime(2026, 12, 2, 12, 0, 0)

        self.assertEqual(
            get_current_time(False, now),
            now.strftime("%I:%M:%S %p"),
        )

    def test_leap_year_date(self):
        now = datetime(2024, 2, 29)

        self.assertEqual(
            get_current_date(now),
            now.strftime("%A, %d %B %Y"),
        )

    def test_live_date(self):
        self.assertIsInstance(
            get_current_date(), str
        )


if __name__ == "__main__":
    unittest.main()