def read_input(fpath: str) -> dict:
    with open(fpath, "r") as f:
        lines = [l.strip() for l in f]

    d = {}
    for l in lines:
        if l.startswith("Seed: "):
            seed = l.replace("Seed: ", "")
            d["seed"] = seed
        elif l.startswith("Password start: "):
            pw_start = l.replace("Password start: ", "")
            # convert to 0-indexed
            d["pw_start"] = int(pw_start) - 1
        elif l.startswith("Password length: "):
            pw_len = l.replace("Password length: ", "")
            d["pw_len"] = int(pw_len)
    return d


def gen_pw(seed: str, max_size: int) -> str:
    cur = seed
    step = 0
    while len(cur) < max_size:
        to_repeat = cur[step : 2 * step + 1]
        cur += "".join(reversed(to_repeat))
        step += 1

    return cur


def solve(seed, pw_start, pw_len) -> str:
    pw_end = pw_start + pw_len
    big_string = gen_pw(seed, max_size=pw_end)
    return big_string[pw_start:pw_end]


def main():
    print(solve(**read_input("input.txt")))


if __name__ == "__main__":
    main()
