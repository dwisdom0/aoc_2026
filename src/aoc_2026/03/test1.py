from textwrap import dedent
from unittest import TestCase

from solution1 import solve


class TestPartOne(TestCase):
    def test1(self):
        forest = dedent("""\
        #...#
        .....
        .....
        .....
        #...#""")
        self.assertEqual(solve(forest.split()), 1)

    def test2(self):
        forest = dedent("""\
        .#..#
        .....
        .....
        .#..#
        .....""")
        self.assertEqual(solve(forest.split()), 1)

    def test3(self):
        forest = dedent("""\
        .....
        .....
        .##..
        .##..
        .....""")
        self.assertEqual(solve(forest.split()), 1)

    def test4(self):
        forest = dedent("""\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#""")
        self.assertEqual(solve(forest.split()), 1)

    def test5(self):
        forest = dedent("""\
        #..#
        .##.
        .##.
        #..#""")
        self.assertEqual(solve(forest.split()), 2)

    def test6(self):
        forest = dedent("""\
        #...#
        .....
        ..#.#
        .....
        #.#.#""")
        self.assertEqual(solve(forest.split()), 2)

    def test7(self):
        forest = dedent("""\
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#""")
        self.assertEqual(solve(forest.split()), 2)

    def test8(self):
        forest = dedent("""\
        .##..
        .##.#
        .....
        #.##.
        ..##.""")
        self.assertEqual(solve(forest.split()), 2)

    def test9(self):
        forest = dedent("""\
        #.#.#
        .....
        #.#.#
        .....
        #.#.#""")
        self.assertEqual(solve(forest.split()), 5)

    def test10(self):
        forest = dedent("""\
        #####
        #####
        #####
        #####
        #####""")
        self.assertEqual(solve(forest.split()), 30)
