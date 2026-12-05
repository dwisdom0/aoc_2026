from unittest import TestCase

from solution1 import solve


class TestPartOne(TestCase):
    def test1(self):
        program = "obbvb"
        self.assertEqual(solve(program), 16)

    def test2(self):
        program = "roygbv"
        self.assertEqual(solve(program), 11)

    def test3(self):
        program = "vbgyor"
        self.assertEqual(solve(program), 30)

    def test4(self):
        program = "vvvvvv"
        self.assertEqual(solve(program), 35)
