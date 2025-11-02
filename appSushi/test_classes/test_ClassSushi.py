import unittest
from appSushi.classes.ClassSushi import make_sushi, SushiError, TooFewRiceError, TooMuchRiceError


class TestClassSushi(unittest.TestCase):
    def setUp(self):
        self.menu = ['california', 'philadelphia', 'yamato']
        self.orders_data = [
            [self.menu, 'bismark', 70],
            [self.menu, 'california', 40],
            [self.menu, 'philadelphia', 110],
            [self.menu, 'yamato', 70]
        ]

    def test_make_sushi(self):
        self.assertEqual(make_sushi(*self.orders_data[3]), 'Ваш заказ: yamato готов.')
        with self.assertRaises(SushiError):
            make_sushi(*self.orders_data[0])
        with self.assertRaises(TooFewRiceError):
            make_sushi(*self.orders_data[1])
        with self.assertRaises(TooMuchRiceError):
            make_sushi(*self.orders_data[2])