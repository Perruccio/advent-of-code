from aoc.all import *


def get_input(file):
    raw = aoc.read_input(2026, 6, file)
    lines =  aoc.parse.as_lines(raw)
    graph = defaultdict(set)
    for line in lines:
        node, adj = line.split("-")
        node = int(node)
        adj = map(int, adj.split(","))
        for a in adj:
            graph[node].add(a)
            graph[a].add(node)
    return graph

@aoc.pretty_solution(1)
def part1(graph):
    graph = deepcopy(graph)
    while len(graph) > 1:
        # iteratively remove the border, until only one remains
        border = {n for n, adj in graph.items() if len(adj) < 4}
        for node in border:
            del graph[node]
        for node in graph:
            graph[node] -= border

    return [*graph][0]


@aoc.pretty_solution(2)
def part2(graph):
    # approach:
    # 1. fix a grid orientation and rotation by choosing a corner as top-left and one of its neighbours
    #    as the right neighbour (4 * 2 possible grids);
    # 2. fill the grid with the values according to the graph;
    # 3. compute the necessary offset and check that nodes with ID 1,2,3 are where they belong.
    side = int(math.sqrt(len(graph)))
    corners = [n for n, adj in graph.items() if len(adj) == 2]
    coord = {}
    for corner in corners:
        for right in graph[corner]:
            grid = [[None]*side for _ in range(side)]
            # top left corner and its down and right neighbours
            grid[0][0] = corner
            grid[0][1] = right
            grid[1][0] = next(n for n in graph[corner] if n != right)
            # fill first row
            for c in range(2, side):
                last = grid[0][c-1]
                other_adj = grid[0][c-2]
                grid[0][c] = next(n for n in graph[last] if len(graph[n]) < 4 and n != other_adj)
            # fill first col
            for r in range(2, side):
                last = grid[r-1][0]
                other_adj = grid[r-2][0]
                grid[r][0] = next(n for n in graph[last] if len(graph[n]) < 4 and n != other_adj)
            # fill inner part
            for r in range(1, side):
                for c in range(1, side):
                    grid[r][c] = (graph[grid[r-1][c]].intersection(graph[grid[r][c-1]]) - {grid[r-1][c-1]}).pop()
            # compute all coordinates once
            coord = {grid[r][c]:(r, c) for r in range(side) for c in range(side)}
            check = {1:(47,30), 2:(29,59), 3:(56,35)}
            # compute the origin offset
            origin = check[1][0] - coord[1][0], check[1][1] - coord[1][1]
            # check given nodes
            for node, (r, c) in check.items():
                if not (origin[0] + coord[node][0] == r and origin[1] + coord[node][1] == c):
                    break
            else:
                return f"{origin[0] + coord[2026][0]},{origin[1] + coord[2026][1]}"

    assert False


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part1(data) == 849
    assert part2(data) == "35,39"
    print("Test OK")


if __name__ == "__main__":
    test()
