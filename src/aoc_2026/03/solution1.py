def read_input(fpath: str) -> list[str]:
    with open(fpath, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines if l.strip() != ""]


def solve(forest: list[str]) -> int:
    squares = set()
    for i, row in enumerate(forest):
        for j, val in enumerate(row):
            if val == ".":
                continue

            # check candidate squares
            for offset, offset_val in enumerate(row[j + 1 :], start=1):
                if offset_val == ".":
                    continue
                square_coords = (
                    (i, j),
                    (i, j + offset),
                    (i + offset, j),
                    (i + offset, j + offset),
                )
                reject = False
                for sc_i, sc_j in square_coords:
                    if sc_i >= len(forest):
                        reject = True
                        break
                    if sc_j >= len(forest[0]):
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
