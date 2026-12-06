def read_input(fpath: str) -> list[str]:
    with open(fpath, "r") as f:
        chars = f.read()

    return chars.strip().replace("[", "").replace("]", "").split()


def emulate(program: list[str]):

    reg = 0
    for ins in program:
        old_reg = reg
        if ins == "bksp":
            if reg == 0:
                continue
            reg = str(reg)[:-1]
            if reg == "":
                reg = 0
            else:
                reg = int(reg)
        elif ins == "oct":
            reg = int(f"{reg:o}")

        # A->B
        elif "->" in ins:
            args = ins.split("->")
            reg = int(str(reg).replace(args[0], args[1]))
        # /A
        elif "/" in ins:
            divisor = int(ins[1:])
            reg = reg // divisor

        # *A
        elif "*" in ins:
            reg *= int(ins[1:])

        # A
        elif reg == 0:
            reg += int(ins)
        else:
            reg = int(str(reg) + ins)

        if len(str(reg)) > 4:
            reg = old_reg

    return reg


def solve(possible_ins: list[str]) -> int:
    # breadth-first search instead of brute forcing it
    # nodes are register values
    # edges are instructions
    seen = set()
    to_visit = [0]
    iters = 0
    while len(to_visit) > 0 and iters < 1_000_000:
        cur = to_visit.pop(0)
        seen.add(cur)
        for ins in possible_ins:
            new_val = emulate([str(cur), ins])
            if new_val in seen:
                continue
            to_visit.append(int(new_val))
        iters += 1

    return sum(seen)


def main():
    tokens = read_input("input.txt")
    print(solve(tokens))


if __name__ == "__main__":
    main()
