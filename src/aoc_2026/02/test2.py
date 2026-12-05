from unittest import TestCase

from solution2 import dist, solve


class TestPartTwo(TestCase):
    def test1(self):
        program = "rybryb"
        self.assertEqual(solve(program), 32)

    def test2(self):
        program = "vrvbvg"
        self.assertEqual(solve(program), 33)

    def test3(self):
        program = "groovyyoyo"
        self.assertEqual(solve(program), 55)

    def test4(self):
        program = "roygbvroygbvroygbv"
        self.assertEqual(solve(program), 103)


class TestDist(TestCase):
    def test_same_color(self):
        for c in "roygbv":
            self.assertEqual(dist(c, c), 6)

    def test_r_b(self):
        self.assertEqual(dist("r", "b"), 4)

    def test_b_y(self):
        self.assertEqual(dist("b", "y"), 4)
