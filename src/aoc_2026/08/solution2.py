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
            d["pw_start"] = int(pw_start) - 1 + 100_000_000_000_000
        elif l.startswith("Password length: "):
            pw_len = l.replace("Password length: ", "")
            d["pw_len"] = int(pw_len)
    return d


def gen_pw(seed: str, max_size: int) -> str:
    # I think at some point it will sort of undo itself right?
    # or maybe I can work backward from a position?
    # like if I know I need to find 100T60 through 100T68
    # then I know I need to find 50Tsomething through 50Tsomething + 8 and reverse it
    # and so on until cut it down to something computable
    #
    # I guess maybe I should keep track of the bounds
    # instead of storing the string
    # store the bounds of that round
    #
    # Or some kind of prefix sum thing
    #
    cur = seed
    step = 0
    while len(cur) < max_size:
        to_repeat = cur[step : 2 * step + 1]
        cur += "".join(reversed(to_repeat))
        step += 1

    return cur


def rollout_spans(seed: str, max_size: int) -> list[tuple[int, int]]:
    spans = [(0, len(seed))]
    endpoint = spans[-1][-1]
    step = 1
    while endpoint < max_size:
        next_endpoint = endpoint + step
        spans.append((endpoint, next_endpoint))
        endpoint = next_endpoint
        step += 1

    return spans


def prefix_sum_until(start: int, max_val: int) -> list[int]:
    total = start
    res = []
    step = 0
    while total < max_val:
        total += step
        res.append(total)
        step += 1
    return res


def solve(seed, pw_start, pw_len) -> str:
    return "wrong"
    pw_end = pw_start + pw_len
    big_string = gen_pw(seed, max_size=pw_end)
    return big_string[pw_start:pw_end]


def main():
    # this is about 14 million values
    # so then I guess we binary search them to find the next one we need?
    _ = prefix_sum_until(6, 100_000_000_000_000)
    # breakpoint()

    # print(solve(**read_input("input.txt")))


if __name__ == "__main__":
    main()
