from collections import defaultdict


def read_input(fpath: str):
    with open(fpath, "r") as f:
        lines = [l.strip() for l in f]

    return [l for l in lines if l != ""]


def build_adj_dict(lines: list[str]) -> dict[int, set[int]]:
    adj_dict = defaultdict(set)
    for line in lines:
        k, csvs = line.split("-")
        vs = {int(v) for v in csvs.split(",")}
        adj_dict[int(k)] = vs
        # for v in vs:
        #     adj_dict[v].add(k)

    return adj_dict


def shortest_path(
    adj_mat: tuple[tuple[int]],
    start: int,
    end: int,
    depth: int = 0,
    seen: set | None = None,
):
    # print(f'call {start=}, {end=}, {depth=}, {seen=}')
    if seen is None:
        seen = {start}
    seen.add(start)

    if depth >= 500:
        raise RuntimeError("recursed too many times")
    if start == end:
        # print(f'return {depth} from call {start=}, {end=}, {depth=}, {seen=}')
        return depth
    best_depth = int(1e9)
    for i, neighbor in enumerate(adj_mat[start]):
        if i in seen:
            continue
        if neighbor == 0:
            continue
        seen.add(i)
        new_depth = shortest_path(adj_mat, i, end, depth + 1, seen)
        seen.remove(i)
        if new_depth >= best_depth:
            continue
        best_depth = new_depth

    # print(f'return {best_depth} from call {start=}, {end=}, {depth=}, {seen=}')
    return best_depth


def build_adj_mat(adj_dict: dict[int, set[int]]) -> tuple[tuple[int]]:
    max_val = 0
    for k, vs in adj_dict.items():
        max_val = max(max_val, k)
        for v in vs:
            max_val = max(max_val, v)

    adj_mat = []
    for _ in range(max_val):
        adj_mat.append([0] * max_val)

    for k, vs in adj_dict.items():
        k_i = k - 1
        for v in vs:
            v_i = v - 1
            adj_mat[k_i][v_i] = 1
            adj_mat[v_i][k_i] = 1
    tuple_adj_mat = []
    for row in adj_mat:
        tuple_adj_mat.append(tuple(row))
    return tuple(tuple_adj_mat)


def solve(adj_mat: tuple[tuple[int]]) -> int:
    # find the midpoint of a graph
    # using an adjacenty matrix
    # I think this means we want to find the node
    # that's equally far from 4 nodes that have exactly 3 edges
    # which seems like a dynamic programming thing
    # like start with the nodes that have 3 edges first
    # and then work our way inwards
    # keeping track of the distance to the 4 neaerest 3-edge nodes

    border_nodes = []
    for i, row in enumerate(adj_mat):
        if sum(row) == 3:
            border_nodes.append(i)
    print(f"{border_nodes=}")

    for node in range(len(adj_mat)):
        border_dist_counts = defaultdict(lambda: 0)
        for border_node in border_nodes:
            print(f"checking {node} to {border_node}...")
            dist = shortest_path(adj_mat, node, border_node)
            border_dist_counts[dist] += 1
        # if any of the distances show up 4 times, that's the midpoint
        for border_dist_count in border_dist_counts.values():
            if border_dist_count == 4:
                # convert back into 1-indexed
                return node + 1

    raise RuntimeError("could not find a midpoint")


def main():
    lines = read_input("input.txt")
    print(solve(build_adj_mat(build_adj_dict(lines))))


if __name__ == "__main__":
    main()
