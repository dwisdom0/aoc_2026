def read_input(fpath: str) -> list[str]:
    with open(fpath, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines if l.strip() != ""]


def build_candidate(top_left: tuple[int, int], top_right: tuple[int, int]):
    down = top_right[0] - top_left[0]
    right = top_right[1] - top_left[1]

    bottom_right = (top_right[0] + right, top_right[1] - down)

    bottom_left = (top_left[0] + right, top_left[1] - down)

    return (top_left, top_right, bottom_right, bottom_left)


def solve(forest: list[str]) -> int:
    squares = set()
    for i, row in enumerate(forest):
        for j, val in enumerate(row):
            if val == ".":
                continue

            # check candidate squares
            for offset_i, offset_row in enumerate(forest[i:], start=0):
                for offset_j, offset_val in enumerate(offset_row[j + 1 :], start=1):
                    if offset_val == ".":
                        continue
                    square_coords = build_candidate(
                        top_left=(i, j), top_right=(i + offset_i, j + offset_j)
                    )
                    reject = False
                    for sc_i, sc_j in square_coords:
                        if sc_i >= len(forest) or sc_i < 0:
                            reject = True
                            break
                        if sc_j >= len(forest[0]) or sc_j < 0:
                            reject = True
                            break
                        if forest[sc_i][sc_j] != "#":
                            reject = True
                            break
                    if reject:
                        continue
                    squares.add(square_coords)
    return len(squares)


def main():
    forest = read_input("input.txt")
    print(solve(forest))


if __name__ == "__main__":
    main()
