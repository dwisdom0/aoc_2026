from unittest import TestCase

from solution2 import emulate, solve


class TestEmulate(TestCase):
    def test1(self):
        ins = ["3"]
        self.assertEqual(emulate(ins), 3)

    def test2(self):
        ins = ["3", "3"]
        self.assertEqual(emulate(ins), 33)

    def test3(self):
        ins = ["*11"]
        self.assertEqual(emulate(ins), 0)

    def test4(self):
        ins = ["123", "*11"]
        self.assertEqual(emulate(ins), 1353)

    def test5(self):
        ins = ["/7"]
        self.assertEqual(emulate(ins), 0)

    def test6(self):
        ins = ["118", "/7"]
        self.assertEqual(emulate(ins), 16)

    def test7(self):
        ins = ["118", "/7", "/7"]
        self.assertEqual(emulate(ins), 2)

    def test8(self):
        ins = ["1->8"]
        self.assertEqual(emulate(ins), 0)

    def test9(self):
        ins = ["0->8"]
        self.assertEqual(emulate(ins), 8)

    def test10(self):
        ins = ["101", "1->8"]
        self.assertEqual(emulate(ins), 808)

    def test11(self):
        ins = ["oct"]
        self.assertEqual(emulate(ins), 0)

    def test12(self):
        ins = ["123", "oct"]
        self.assertEqual(emulate(ins), 173)

    def test13(self):
        ins = ["123", "oct", "oct"]
        self.assertEqual(emulate(ins), 255)

    def test14(self):
        ins = ["bksp"]
        self.assertEqual(emulate(ins), 0)

    def test15(self):
        ins = ["26", "bksp"]
        self.assertEqual(emulate(ins), 2)

    def test16(self):
        ins = ["26", "bksp", "bksp"]
        self.assertEqual(emulate(ins), 0)

    def test17(self):
        ins = ["26", "bksp", "bksp", "bksp"]
        self.assertEqual(emulate(ins), 0)


class TestSolve(TestCase):
    def test1(self):
        ins_list = ["9", "*9", "/2", "1->9", "oct", "bksp"]
        self.assertEqual(solve(ins_list), 35332647)
