from solution1 import get_neighbors


def read_input(fpath: str) -> list[str]:
    with open(fpath, "r") as f:
        lines = [l.strip() for l in f]
    return [l for l in lines if l != ""]


def solve(
    adj_mat: tuple[tuple[int]], fixed_points: dict[int, tuple], light_id: int
) -> str:

    # I think start at the fixed points
    # or should I start by making the grid and then
    # searching for rotations that can make it align to the fixed points
    #
    # maybe explore out from the fixed points until I find the other fixed points
    # and then I'll know how far away each one is I guess?
    # I mean I already know
    # idk this is kind of going back to the shortest path stuff
    # like I need to know how to get from one point to another
    # and record the path so I know which way is up and down
    # but I think it might just be that I need to get the corners fixed
    # to a grid
    # and start from there
    # like I think I can just calculate the side lengths from the total number of poitns
    # since it's a dense grid
    # but I could also explore from one corner to another to lay them all out
    # since I know the border pieces only have 3 edges

    corner_nodes = []
    for node, row in enumerate(adj_mat):
        if sum(row) == 2:
            corner_nodes.append(node)

    # figure out which corners are connected to each other
    # start at one corner
    root = corner_nodes[0]
    seen = []
    neighbors = get_neighbors(adj_mat, root)
    while len(neighbors) == 3:
        for neighbor in neighbors:
            next_neighbors = get_neighbors(adj_mat, neighbor)
            if len(next_neighbors) == 4:
                continue
            if len(next_neighbors) == 3:
                seen.append(neighbor)
                neighbors = next_neighbors
                continue

    return "0,0"
