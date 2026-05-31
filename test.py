import unittest


def calc(s, l, p):
    m = l * 12
    mp = p / 100 / 12
    if mp == 0:
        return round(s / m, 2)
    return round(s * (mp * (1 + mp) ** m) / ((1 + mp) ** m - 1), 2)


class TestMortgage(unittest.TestCase):
    def test1(self):
        self.assertTrue(calc(3000000, 15, 12) > 0)

    def test2(self):
        self.assertEqual(calc(100000, 5, 0), 1666.67)

    def test3(self):
        self.assertIsInstance(calc(10000, 1, 10), float)


unittest.main()