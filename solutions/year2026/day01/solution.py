from aoc.all import *


def get_input(file):
    df = aoc.read_df(2026, 1, file, names=["id"])
    return df


@aoc.pretty_solution(1)
def part1(df):
    freq = df["id"].value_counts()
    return np.prod(freq.nlargest(3).index)


@aoc.pretty_solution(2)
def part2(df):
    freq = df["id"].value_counts()
    return np.prod(freq.nsmallest(3).index)

def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part1(deepcopy(data)) == 273992372
    assert part2(data) == 100606968
    print("Test OK")


if __name__ == "__main__":
    test()
