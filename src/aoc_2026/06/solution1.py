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

    return adj_dict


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


def get_neighbors(adj_mat: tuple[tuple[int]], node: int) -> list[int]:
    row = adj_mat[node]
    neighbors = []
    for i, val in enumerate(row):
        if val == 1:
            neighbors.append(i)
    return neighbors


def solve(adj_mat: tuple[tuple[int]]) -> int:

    # figure out the border circle
    # the 4 corners with only 2 edges
    # and the sides with 3 edges
    # then find all the ones that are adjacent to the border
    # add them to the border
    # and so on until we reach the center
    seen = set()
    active_border = set()
    for node, row in enumerate(adj_mat):
        row_sum = sum(row)
        if row_sum == 2 or row_sum == 3:
            seen.add(node)
            active_border.add(node)

    # eventually we'll circle all the way down to the final 8
    # around the final center node
    last_added_to_seen = 0
    while len(active_border) > 1:
        new_active_border = set()

        # add all the interior neighbors to a new border ring
        # that we'll use as the border during the next loop
        for border_node in active_border:
            neighbors = get_neighbors(adj_mat, border_node)
            for neighbor in neighbors:
                if neighbor not in seen:
                    new_active_border.add(neighbor)
                    seen.add(neighbor)
                    last_added_to_seen = neighbor
        active_border = new_active_border

    # convert back to 1-indexed
    return last_added_to_seen + 1


def main():
    lines = read_input("input.txt")
    print(solve(build_adj_mat(build_adj_dict(lines))))


if __name__ == "__main__":
    main()
