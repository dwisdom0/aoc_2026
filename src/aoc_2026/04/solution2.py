def read_input(fpath: str) -> str:
    with open(fpath, "r") as f:
        lines = f.readlines()
    return "".join([l.strip() for l in lines if l.strip() != ""])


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


def factor(n: int) -> list[int]:
    return [i for i in range(1, abs(n) + 1) if n % i == 0]


def solve_single(barcode: str) -> int:

    # the example test case takes about 110 seconds but it does find the solution
    # it slows down after about fragment length 13
    # the real input slows down around fragment length 5 or 6
    # so I need a different solution

    # this might be another breadth-first search thing
    # but I don't think so actually
    # since each fragment is unique
    # so I'm no really pruning any nodes but doing BFS
    #
    # I think I need to know more about prefix stuff
    # like I need to know early on what prefixes are impossible
    # so I don't have to check them later
    # but the length of the fragment changes each time so I can't rule out a whole prefix
    # because a longer version with that same prefix could align better
    #
    # is there some way to work backwards from the constraints?
    # like reducing a fraction sort of?
    # like if I find a common factor or something?
    #
    #
    # what if I'm just searching in a bad way
    # like what if I brute force starting from the left
    # and then when I get to a question mark, I try all rainbow colors
    # and keep track of any that are not definitely impossible?
    # or idk, just try to brute force check all possibilities
    # so if none of the first one works, move to the next question mark
    # and then do the product of those
    # I think this is what I did for part one just said a different way, nevermind
    #
    #
    # new idea
    # what if we try chunking the barcode into smaller and smaller chunk sizes
    # until we find a chunk size that has overlap
    # so try splitting in 2 and check whether it has any constraint violations like
    # r????
    # b????
    # wouldn't work because r and b are both at position 0 after chunking and aligning
    # and then keep lowering the chunk size until we find a chunking that aligns without violations
    # actually probably search up from 1 instead of down from len-1
    # idk it doesn't matter, but this should be O(n^2) instead of O(n_unique^n_wildcards)

    for frag_len in range(1, len(barcode) + 1):
        frag = barcode[:frag_len]
        cmp_start = frag_len
        cmp_end = 2 * frag_len

        bad_frag = False

        while cmp_start < len(barcode) and bad_frag is False:
            new_frag = ""
            for f, c in zip(frag, barcode[cmp_start:cmp_end]):
                # if they match, that's fine
                if f == c or f != c and c == "?":
                    new_frag += f
                # if frag has a wildcard, overwrite it with cmp's value
                elif f != c and f == "?":
                    new_frag += c
                # if we hit a constraint we can't satisfy, this frag length doesn't work
                else:
                    bad_frag = True
                    break
            frag = new_frag
            cmp_start += frag_len
            cmp_end += frag_len

        if bad_frag:
            continue
        return frag_len


def main():
    print(solve_single(read_input("input.txt")))


if __name__ == "__main__":
    main()
