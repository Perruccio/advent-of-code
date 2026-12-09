from aoc.all import *
import sympy as sp


def get_input(file):
    raw = aoc.read_input(2026, 7, file)
    loc = []
    for line in aoc.parse.as_lines(raw):
        words = line.split(" ")
        loc.append((words[0], *words[2:]))
    return tuple(loc)


def symbol(name):
    return sp.Symbol(f"{name}0"), sp.Symbol(f"{name}1")


@cache
def solve(data):
    # every line is converted in a linear equation
    # the whole system is solved by sympy.linsolve
    eqs = []
    for var1, *words in data:
        x = symbol(var1)
        if words[0] == "at":
            coords = tuple(map(int, words[1].split(",")))
            eqs.extend(x[k] - coords[k] for k in range(2))
        elif words[0] == "between":
            y, z = symbol(words[1]), symbol(words[3])
            eqs.extend(2 * x[k] - y[k] - z[k] for k in range(2))
        elif words[-2] == "from":
            y = symbol(words[-1])
            offset = tuple(map(int, words[0].split(",")))
            eqs.extend(offset[k] + y[k] - x[k] for k in range(2))
        else:
            raise ValueError(f"unknown rule for {var1}: {words}")

    unknowns = list(aoc.math.union(e.free_symbols for e in eqs))
    sol = sp.linsolve(eqs, unknowns)
    return dict(zip(unknowns, *sol))


@aoc.pretty_solution(1)
def part1(data):
    sol = solve(data)
    var = symbol("SHOVEL")
    return f"{sol[var[0]]},{sol[var[1]]}"


@aoc.pretty_solution(2)
def part2(data):
    sol = solve(data)
    var = symbol("X")
    return f"{sol[var[0]]},{sol[var[1]]}"


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part1(data) == "19154,14022"
    assert part2(data) == "11472,12765"
    print("Test OK")


if __name__ == "__main__":
    test()
