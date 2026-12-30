from math import prod
from itertools import count
DIRS = (-1, 1, -1j, 1j)

def parse(file_name):
    with open(file_name) as file:
        return file.read().split("\n\n")

def process_and_bfs_maze(raw_maze):
    positions = {x + y * 1j: char
            for y, line in enumerate(raw_maze.splitlines())
            for x, char in enumerate(line) if char != "#"}
    index = {pos: i for i, pos in enumerate(positions)}
    moves = [tuple(index.get(pos + dir, i) for dir in DIRS) for pos, i in index.items()]
    queue = [index[pos] for pos, char in positions.items() if char == "S"]
    dists = [0 if char == "S" else -1 for char in positions.values()]
    for pos in queue: # BFS from multiple sources
        for nhbr in moves[pos]:
            if dists[nhbr] == -1:
                dists[nhbr] = dists[pos] + 1
                queue.append(nhbr)
    bots = [index[pos] for pos, char in positions.items() if char == "@"]
    return moves, dists, bots

def independent_cost(dists, bots):
    return sum(dists[b] for b in bots)

def broadcast_cost(moves, dists, bots):
    def cost_lower_bound(state):
        return max([dists[pos] for pos in state])
    start = frozenset(bots) # Set allows bots to collapse
    buckets = [[start], [], []]  # Only need 3 buckets as the cost can go up at most by 2
    seen = set()
    for cost in count(cost_lower_bound(start)):
        while buckets[0]:
            state = buckets[0].pop()
            if state in seen:
                continue
            seen.add(state)
            remaining = cost_lower_bound(state)
            if remaining == 0:
                return cost
            # Each bot four moves put into one set of positions per direction.
            successors = set(map(frozenset, zip(*(moves[bot] for bot in state))))
            for successor in successors - seen:
                buckets[cost_lower_bound(successor) - remaining + 1].append(successor)
        buckets = buckets[1:] + [[]]

def part_1(mazes):
    return prod(independent_cost(dist, bots) for _, dist, bots in mazes)

def part_2(mazes):
    return prod(broadcast_cost(*maze) for maze in mazes)

def day_10():
    raw_mazes = parse("day10.txt")
    mazes = [process_and_bfs_maze(raw_maze) for raw_maze in raw_mazes]
    return part_1(mazes), part_2(mazes)

print(day_10())