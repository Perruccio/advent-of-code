from aoc.all import *


def get_input(file):
    raw = aoc.read_input(2026, 3, file)
    lines = aoc.parse.as_lines(raw)
    return {
        (r, c)
        for r, line in enumerate(lines)
        for c, point in enumerate(line)
        if point == "#"
    }


@aoc.pretty_solution(1)
def part1(data):
    res = 0
    for (r1, c1), (r2, c2) in permutations(data, 2):
        # evey square is counted only when the 2 points
        # form the diagonal
        if c1 < c2 and r2 - r1 == c2 - c1 and {(r1, c2), (r2, c1)} < data:
            res += 1
    return res


@aoc.pretty_solution(2)
def part2(data):
    # using complex numbers to facilitate 2d geometry:
    # multiplying a number by i (1j) rotates it by pi/2
    # counterclockwise
    data = {r + 1j * c for r, c in data}

    res = 0
    for p1, p2 in permutations(data, 2):
        side = p2 - p1
        # p1 and p2 constitutes a side
        # find the other vertices
        p3 = p2 + side * 1j
        p4 = p3 - side
        if {p3, p4} < data:
            res += 1
    # NB the same square is counted 4 times,
    # once for each side
    return res // 2


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part1(data) == 334
    assert part2(data) == 1620
    print("Test OK")


if __name__ == "__main__":
    test()
