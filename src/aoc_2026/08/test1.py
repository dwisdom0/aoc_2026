from unittest import TestCase

from solution1 import gen_pw, solve


class TestPartOne(TestCase):
    def setUp(self):
        self.seed = "abcde"

    def test_pw1(self):
        answer = "abcdea"
        self.assertEqual(gen_pw(self.seed, max_size=len(answer)), answer)

    def test_pw2(self):
        answer = "abcdeacb"
        self.assertEqual(gen_pw(self.seed, max_size=len(answer)), answer)

    def test_pw3(self):
        answer = "abcdeacbedc"
        self.assertEqual(gen_pw(self.seed, len(answer)), answer)

    def test_pw4(self):
        answer = "abcdeacbedccaed"
        self.assertEqual(gen_pw(self.seed, len(answer)), answer)

    def test_pw5(self):
        answer = "abcdeacbedccaedebcae"
        self.assertEqual(gen_pw(self.seed, len(answer)), answer)

    def test_pw6(self):
        answer = "abcdeacbedccaedebcaecdebca"
        self.assertEqual(gen_pw(self.seed, len(answer)), answer)

    def test_solve(self):
        self.assertEqual(solve(self.seed, 60 - 1, 8), "dceacbed")
