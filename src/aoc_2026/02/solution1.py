def read_input(fpath: str) -> str:
    with open(fpath, "r") as f:
        lines = f.readlines()

    return lines[0].strip()


def solve(program: str) -> int:
    rainbow = {c: n for n, c in enumerate("roygbv")}
    cur = "r"
    steps = 0

    for color in program:
        old = rainbow[cur]
        new = rainbow[color]
        # next instance of that color is in the next rainbow,
        # not the current rainbow
        if new <= old:
            steps += 6 - old
            steps += new
            cur = color
            continue
        steps += new - old
        cur = color

    return steps


def main():
    program = read_input("input.txt")
    print(solve(program))


if __name__ == "__main__":
    main()
