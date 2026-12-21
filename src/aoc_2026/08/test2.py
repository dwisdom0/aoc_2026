from unittest import TestCase

from solution2 import rollout_spans, solve


class TestPartTwo(TestCase):
    def setUp(self):
        self.seed = "abcde"

    def test_rollout(self):
        answer = "abcdeacbedccaedebcaecdebca"
        self.assertEqual(
            rollout_spans(self.seed, len(answer)),
            [(0, 5), (5, 6), (6, 8), (8, 11), (11, 15), (15, 20), (20, 26)],
        )

    def test_huge_rollout(self):
        # this is about 14 million spans
        _ = rollout_spans(self.seed, 100_000_000_000_000)
        self.assertTrue(False)

    def test_solve(self):
        self.assertEqual(solve(self.seed, 60 - 1 + 100_000_000_000_000, 8), "edebcaac")
