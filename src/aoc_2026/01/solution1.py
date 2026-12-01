def read_input(fpath: str):
    with open(fpath, "r") as f:
        lines = f.readlines()
        lines = [int(l.strip()) for l in lines]
    return lines


def main():
    ids = read_input("input.txt")
    counts = {}
    for i in ids:
        if i not in counts:
            counts[i] = 1
            continue
        counts[i] += 1

    ranked = sorted(
        [(k, v) for k, v in counts.items()], key=lambda x: x[1], reverse=True
    )
    return ranked[0][0] * ranked[1][0] * ranked[2][0]


if __name__ == "__main__":
    print(main())
