from unittest import TestCase

from solution1 import build_adj_dict, build_adj_mat, shortest_path, solve


class TestPartOne(TestCase):
    def test_adj_dict(self):
        s = [
            "7-8",
            "6-9,8",
            "1-4,6",
            "5-7,6,2",
            "9-2,4",
            "3-1",
            "8-3",
        ]

        target_dict = {
            7: {8},
            6: {9, 8},
            1: {4, 6},
            5: {7, 6, 2},
            9: {2, 4},
            3: {1},
            8: {3},
        }

        # TODO: should it include the other direction too?
        # like add 5 to 7: {8} to get 7: {8, 5}
        # since we have 5: {7, ...}
        # or just do that in the adj matrix
        adj_dict = build_adj_dict(s)

        self.assertEqual(set(adj_dict.keys()), set(target_dict.keys()))
        for k, v in adj_dict.items():
            self.assertEqual(v, target_dict[k])

    def test_adj_mat(self):
        adj_dict = {
            7: {8},
            6: {9, 8},
            1: {4, 6},
            5: {7, 6, 2},
            9: {2, 4},
            3: {1},
            8: {3},
        }
        self.assertEqual(
            build_adj_mat(adj_dict),
            (
                # 1 2 3 4 5 6 7 8 9
                (0, 0, 1, 1, 0, 1, 0, 0, 0),  # 1
                (0, 0, 0, 0, 1, 0, 0, 0, 1),  # 2
                (1, 0, 0, 0, 0, 0, 0, 1, 0),  # 3
                (1, 0, 0, 0, 0, 0, 0, 0, 1),  # 4
                (0, 1, 0, 0, 0, 1, 1, 0, 0),  # 5
                (1, 0, 0, 0, 1, 0, 0, 1, 1),  # 6
                (0, 0, 0, 0, 1, 0, 0, 1, 0),  # 7
                (0, 0, 1, 0, 0, 1, 1, 0, 0),  # 8
                (0, 1, 0, 1, 0, 1, 0, 0, 0),  # 9
            ),
        )

    def test_solve(self):
        adj_mat = (
            # 1 2 3 4 5 6 7 8 9
            (0, 0, 1, 1, 0, 1, 0, 0, 0),  # 1
            (0, 0, 0, 0, 1, 0, 0, 0, 1),  # 2
            (1, 0, 0, 0, 0, 0, 0, 1, 0),  # 3
            (1, 0, 0, 0, 0, 0, 0, 0, 1),  # 4
            (0, 1, 0, 0, 0, 1, 1, 0, 0),  # 5
            (1, 0, 0, 0, 1, 0, 0, 1, 1),  # 6
            (0, 0, 0, 0, 1, 0, 0, 1, 0),  # 7
            (0, 0, 1, 0, 0, 1, 1, 0, 0),  # 8
            (0, 1, 0, 1, 0, 1, 0, 0, 0),  # 9
        )
        self.assertEqual(solve(adj_mat), 6)

    def test_shortest_path4_1(self):
        adj_mat = (
            # 0 1 2 3
            (0, 1, 1, 1),  # 0
            (1, 0, 1, 1),  # 1
            (1, 1, 0, 1),  # 2
            (1, 1, 1, 0),  # 3
        )

        for i in range(len(adj_mat)):
            # print(f'\nstart test {i} -> {i}')
            self.assertEqual(shortest_path(adj_mat, i, i), 0)
            if i == 0:
                continue
            # print(f'\nstart test {0} -> {i}')
            self.assertEqual(shortest_path(adj_mat, 0, i), 1)

    def test_shortest_path4_2(self):
        adj_mat = (
            # 0 1 2 3
            (0, 1, 0, 0),  # 0
            (1, 0, 1, 0),  # 1
            (0, 1, 0, 1),  # 2
            (0, 0, 1, 0),  # 3
        )
        self.assertEqual(shortest_path(adj_mat, 0, 0), 0)
        self.assertEqual(shortest_path(adj_mat, 0, 1), 1)
        self.assertEqual(shortest_path(adj_mat, 0, 2), 2)
        self.assertEqual(shortest_path(adj_mat, 0, 3), 3)

        self.assertEqual(shortest_path(adj_mat, 1, 0), 1)
        self.assertEqual(shortest_path(adj_mat, 1, 1), 0)
        self.assertEqual(shortest_path(adj_mat, 1, 2), 1)
        self.assertEqual(shortest_path(adj_mat, 1, 3), 2)

        self.assertEqual(shortest_path(adj_mat, 2, 0), 2)
        self.assertEqual(shortest_path(adj_mat, 2, 1), 1)
        self.assertEqual(shortest_path(adj_mat, 2, 2), 0)
        self.assertEqual(shortest_path(adj_mat, 2, 3), 1)

        self.assertEqual(shortest_path(adj_mat, 3, 0), 3)
        self.assertEqual(shortest_path(adj_mat, 3, 1), 2)
        self.assertEqual(shortest_path(adj_mat, 3, 2), 1)
        self.assertEqual(shortest_path(adj_mat, 3, 3), 0)

    def test_shortest_path2(self):
        adj_mat = (
            (0, 1),
            (1, 0),
        )
        self.assertEqual(shortest_path(adj_mat, 0, 0), 0)
        self.assertEqual(shortest_path(adj_mat, 0, 1), 1)
        self.assertEqual(shortest_path(adj_mat, 1, 1), 0)
        self.assertEqual(shortest_path(adj_mat, 1, 0), 1)

    def test_shortest_path3(self):
        adj_mat = (
            (0, 1, 0),
            (1, 0, 1),
            (0, 1, 0),
        )

        # print('\nstart test 0 -> 1')
        self.assertEqual(shortest_path(adj_mat, 0, 1), 1)
        # print('\nstart test 1 -> 0')
        self.assertEqual(shortest_path(adj_mat, 1, 0), 1)
        # print('\nstart test 0 -> 2')
        self.assertEqual(shortest_path(adj_mat, 0, 2), 2)
        # print('\nstart test 2 -> 0')
        self.assertEqual(shortest_path(adj_mat, 2, 0), 2)
