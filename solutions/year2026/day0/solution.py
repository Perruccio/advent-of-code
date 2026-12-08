from aoc.all import *


def get_input(file):
    raw = aoc.read_input(2026, , file)
    return

@aoc.pretty_solution(1)
def part1(data):
    return

@aoc.pretty_solution(2)
def part2(data):
    return    


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part1(data) == 0
    # assert part2(data) == 0
    print("Test OK")


if __name__ == "__main__":
    test()
