from itertools import product


def read_input(fpath: str) -> list[str]:
    with open(fpath, "r") as f:
        chars = f.read()

    return chars.strip().replace("[", "").replace("]", "").split()


def emulate(ins: list[str]):
    reg = 0
    for i in ins:
        if i == "bksp":
            if reg == 0:
                continue
            reg = str(reg)[:-1]
            if reg == "":
                reg = 0
            else:
                reg = int(reg)
        elif i == "oct":
            reg = int(f"{reg:o}")

        # A->B
        elif "->" in i:
            args = i.split("->")
            reg = int(str(reg).replace(args[0], args[1]))
        # /A
        elif "/" in i:
            divisor = int(i[1:])
            reg = reg // divisor

        # *A
        elif "*" in i:
            reg *= int(i[1:])

        # A
        elif reg == 0:
            reg += int(i)
        else:
            reg = int(str(reg) + i)

    return reg


def solve(possible_ins: list[str]) -> int:
    options = []
    for l in range(1, 4):
        options.extend(product(possible_ins, repeat=l))

    seen = set()
    for ins in options:
        seen.add(emulate(ins))

    return sum(seen)


def main():
    tokens = read_input("input.txt")
    print(solve(tokens))


if __name__ == "__main__":
    main()
