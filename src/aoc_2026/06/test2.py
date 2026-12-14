from unittest import TestCase

from solution1 import build_adj_mat
from solution2 import solve


class TestPartTwo(TestCase):
    def test_solve(self):
        adj_dict = {
            7: {8},
            6: {9, 8},
            1: {4, 6},
            5: {7, 6, 2},
            9: {2, 4},
            3: {1},
            8: {3},
        }
        adj_mat = build_adj_mat(adj_dict)

        fixed_lights = {
            1: (11, 20),
            2: (10, 22),
            3: (12, 22),
        }

        self.assertEqual(solve(adj_mat, fixed_lights, light_id=7), "12,22")
