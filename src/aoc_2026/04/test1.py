from unittest import TestCase

from solution1 import solve_single


class TestSolveSingle(TestCase):
    def test1(self):
        self.assertEqual(solve_single("rgbrgbrgbr"), 3)

    def test2(self):
        self.assertEqual(solve_single("?rv"), 2)

    def test3(self):
        self.assertEqual(solve_single("o??v???y"), 5)

    def test4(self):
        self.assertEqual(solve_single("??bg?v??"), 4)

    def test5(self):
        self.assertEqual(solve_single("??b?????"), 1)

    def test6(self):
        self.assertEqual(solve_single("???"), 1)
