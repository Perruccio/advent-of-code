from aoc.all import *


def get_input(file):
    raw = aoc.read_input(2026, 4, file)
    return aoc.parse.as_lines(raw)


def compatible(code, k):
    """check that a code is compatible with a period of length k"""
    # morally:
    # split code in chunks of length k and
    # check that all chunks are compatible:
    # chunks are compatible if for every index i,
    # set(all chunks[i]) is at most one character (ignoring "?")
    return all(len(set(code[i::k]) - {"?"}) <= 1 for i in range(k))


def min_period(code):
    """return len of minimum period"""
    return next(k for k in range(1, len(code) + 1) if compatible(code, k))


@aoc.pretty_solution(1)
def part1(data):
    return sum(min_period(code) for code in data)


@aoc.pretty_solution(2)
def part2(data):
    return min_period("".join(data))


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    assert part1(["rgbrgbrgbr"]) == 3
    assert part1(["?rv"]) == 2
    assert part1(["o??v???y"]) == 5
    assert part1(["??bg?v??"]) == 4
    assert part1(["??b?????"]) == 1
    assert part1(["???"]) == 1

    data = get_input("input.txt")
    assert part1(data) == 8117
    assert part2(data) == 1898
    print("Test OK")


if __name__ == "__main__":
    test()
