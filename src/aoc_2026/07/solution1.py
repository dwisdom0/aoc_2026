from dataclasses import dataclass


@dataclass
class Point:
    name: str
    x: int | None = None
    y: int | None = None
    between: list[str] | None = None
    point_away: str | None = None
    x_away: int | None = None
    y_away: int | None = None

    @staticmethod
    def p(a: str | int):
        if a is None:
            return "unk"
        return str(a)

    def __repr__(self):
        p = self.p
        s = f"{self.name} ({p(self.x)},{p(self.y)})"
        if self.between is not None:
            s += f" {p(self.between[0])} <> {p(self.between[1])}"
        if self.point_away is not None:
            s += f" ({p(self.point_away)}+{p(self.x_away)},{p(self.point_away)}+{p(self.y_away)})"
        return s


def read_input(fpath: str):
    with open(fpath, "r") as f:
        lines = [l.strip() for l in f]
    return [l for l in lines if l != ""]


def parse_lines(lines: list[str]) -> dict[str, Point]:
    points = {}

    for line in lines:
        if "is at" in line:
            name, coords = line.split(" is at ")
            x, y = coords.split(",")
            points[name] = Point(name=name, x=int(x), y=int(y))
        elif "from" in line:
            name, rest = line.split(" is ")
            coords, other = rest.split(" from ")
            x_away, y_away = coords.split(",")
            points[name] = Point(
                name=name, point_away=other, x_away=int(x_away), y_away=int(y_away)
            )
        elif "between" in line:
            name, others = line.split(" is between ")
            other0, other1 = others.split(" and ")
            points[name] = Point(name=name, between=[other0, other1])

    return points


def solve(lines: list[str]) -> tuple[int]:
    # have to build the dependency graph of SHOVEL
    # and then solve the things we need to solve
    # I don't really have any idea how to build that

    points = parse_lines(lines)
    print(points)

    solved_points = {
        k for k, pt in points.items() if pt.x is not None and pt.y is not None
    }
    unsolved_points = ["SHOVEL"]
    while len(unsolved_points) > 0:
        print(f"{unsolved_points=}")
        pt = points[unsolved_points.pop(0)]

        if pt.name in solved_points:
            print(f"{pt.name} in solved_points")
            continue

        elif pt.x is not None and pt.y is not None:
            print(f"{pt.name} has x,y set")
            solved_points.add(pt.name)
            continue

        elif pt.between is not None:
            for name in pt.between:
                if name not in solved_points:
                    print(f"{pt.name} needs {name}")
                    unsolved_points.append(name)
            continue

            pt.x = min(pt.between[0].x, pt.between[1].x) + abs(
                pt.between[0].x - pt.between[1].x
            )
            pt.y = min(pt.between[0].y, pt.between[1].y) + abs(
                pt.between[0].y - pt.between[1].y
            )
            solved_points.add(pt.name)

        elif pt.point_away is not None:
            away = points[pt.point_away]
            if away.name not in solved_points:
                print(f"{pt.name} needs {away.name}")
                unsolved_points.append(away.name)
                continue

            assert away.x is not None
            assert pt.x_away is not None
            assert away.y is not None
            assert pt.y_away is not None

            pt.x = away.x + pt.x_away
            pt.y = away.y + pt.y_away
            solved_points.add(pt.name)

        else:
            raise RuntimeError("can't determine constraints")

    # and then I don't really know what to do once I have the whole chain
    # like once I get to the end of the chain, how do I return back up the chain
    # i guess recursively
    # so I'll probably rewrite this
    # or keep track of the things in the chain somehow instead of popping them
    # and dropping them
