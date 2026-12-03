from aoc.all import *


def get_input(file):
    raw = aoc.read_input(2026, 2, file)
    return raw

def dist(start, end):
    waypoints = "roygbv"
    start_point = waypoints.find(start)
    end_point = waypoints.find(end)
    d = (end_point - start_point + len(waypoints)) % len(waypoints)
    if d == 0:
        return len(waypoints)
    return d

@aoc.pretty_solution(1)
def part1(data):
    res = 0
    pos = "r"
    for instruction in data:
        res += dist(pos, instruction)
        pos = instruction
    return res

@aoc.pretty_solution(2)
def part2(data):
    waypoints = "roygbv"
    l = len(waypoints)
    c = Counter(data)
    pos = "r"
    res = l * c[pos]
    for i in range(-1, -l, -1): 
        if c[waypoints[i]] == 0:
            continue
        res += dist(pos, waypoints[i])
        res += l * (c[waypoints[i]]-1)
        pos = waypoints[i]
    return res


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part2(data) == 6391
    assert part1(data) == 3880
    print("Test OK")


if __name__ == "__main__":
    test()
