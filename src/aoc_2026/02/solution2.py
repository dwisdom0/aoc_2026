def read_input(fpath: str) -> str:
    with open(fpath, "r") as f:
        lines = f.readlines()

    return lines[0].strip()


def dist(start: str, end: str) -> int:
    if start == end:
        return 6
    rainbow = {c: n for n, c in enumerate("roygbv")}
    start_pos = rainbow[start]
    end_pos = rainbow[end]
    if end_pos <= start_pos:
        # next instance of that color is in the next rainbow,
        # not the current rainbow
        return 6 - (start_pos - end_pos)
    return end_pos - start_pos


def solve(program: str) -> int:
    # count each color
    color_counts = {c: 0 for c in "roygbv"}
    for c in program:
        color_counts[c] += 1

    cur = "r"
    steps = 0

    for _ in program:
        best_dist = 0
        best_color = ""
        for color in [c for c, count in color_counts.items() if count > 0]:
            d = dist(cur, color)
            if d > best_dist:
                best_dist = d
                best_color = color
        assert best_color in color_counts

        steps += best_dist
        # print(f'{cur=}')
        # print(f"{best_color=}")
        # print(f"{best_dist=}")
        # print(f"{steps=}\n")
        cur = best_color
        color_counts[best_color] -= 1

    return steps


def main():
    program = read_input("input.txt")
    print(solve(program))


if __name__ == "__main__":
    main()
