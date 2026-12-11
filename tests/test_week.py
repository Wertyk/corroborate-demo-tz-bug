import unittest
from datetime import datetime

from shop.week import order_week

ORDER_TS = 1796596200  # 2026-12-06 22:30:00 UTC


class WeekTest(unittest.TestCase):
    def test_week_number_local(self):
        expected = datetime.fromtimestamp(ORDER_TS).isocalendar().week
        self.assertEqual(order_week(ORDER_TS), expected)
