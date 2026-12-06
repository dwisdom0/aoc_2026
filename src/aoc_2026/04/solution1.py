from itertools import product


def read_input(fpath: str) -> list[str]:
    with open(fpath, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines if l.strip() != ""]


def check(fragment: str, barcode: str):
    constraints = {}
    for i, c in enumerate(barcode):
        if c == "?":
            continue
        constraints[i] = c

    test = ""
    while len(test) < len(barcode):
        test += fragment

    for i, c in constraints.items():
        if test[i] != c:
            return False
    return True


def solve_single(barcode: str) -> int:
    unique = set(barcode) - set("?")
    if len(unique) < 1:
        return max(len(unique), 1)
    for frag_len in range(1, len(barcode) + 1):
        frag_base = barcode[:frag_len]
        wildcards = []
        for i, c in enumerate(frag_base):
            if c == "?":
                wildcards.append(i)
        wildcard_allocations = list(product(unique, repeat=len(wildcards)))
        for allocation in wildcard_allocations:
            frag_to_check = [c for c in frag_base]
            for wildcard, new_color in zip(wildcards, allocation):
                frag_to_check[wildcard] = new_color
            if check("".join(frag_to_check), barcode):
                return len(frag_to_check)
    return len(barcode)


def solve(barcodes: list[str]) -> int:
    return sum([solve_single(barcode) for barcode in barcodes])


def main():
    print(solve(read_input("input.txt")))


if __name__ == "__main__":
    main()
