SHAPES = {
    "|": ("UD", 2),   "-": ("LR", 3),
    "F": ("DR", 5),   "7": ("DL", 7),
    "L": ("UR", 11),  "J": ("UL", 13),
    ".": ("UDLR", 0), "#": ("", 0)
}
VECTORS = dict(zip("UDLR", (-1j, 1j, -1, 1)))
DIRS = {c: {VECTORS[d] for d in dirs} for c, (dirs, _) in SHAPES.items()}
COST_BY_SHAPE = {frozenset(DIRS[c]): cost for c, (_, cost) in SHAPES.items()}

def parse(file_name):
    with open(file_name) as file:
        # Map each vertex to its claimed neighbours
        return {c + r*1j: {c + r*1j + d for d in DIRS[char]}
            for r, line in enumerate(file)
            for c, char in enumerate(line.strip())}

def traverse_path(G, start, neighbour):
    # Path from start to nxt until an unsettled vertex
    prev, curr = start, neighbour
    while len(G[curr]) == 2:
        v, w = G[curr]
        prev, curr = curr, w if v == prev else v
    return curr

def resolve_traces(G, avoid_cycles=False):
    unsettled = {v for v in G if len(G[v]) > 2}
    while unsettled:
        old = {v: G[v].copy() for v in unsettled}
        for v in unsettled:
            # Remove unreciprocated relationships, v to w only if w exists and has a connection 
            G[v].intersection_update(w for w in old[v] if w in G and v in G[w])
            settled = [w for w in G[v] if len(G[w]) == 2]
            if len(settled) == 2:
                # Vertex is settled
                G[v] = set(settled)
            elif len(settled) == 1 and avoid_cycles:
                # Follow the path to the next unsettled vertex
                G[v].discard(traverse_path(G, v, settled[0]))
        if all(G[v] == old[v] for v in unsettled): break # Repeat till stable
        unsettled = {v for v in unsettled if len(G[v]) != 2}
    return G

def total_time(G):
    return sum(
        COST_BY_SHAPE[frozenset(w - v for w in neighbours)] 
        * int(1 + v.imag + 1000 * v.real)
        for v, neighbours in G.items() if len(neighbours) == 2
    )

def part_1_2(G, avoid_cycles=False):
    mutated_G = resolve_traces(G, avoid_cycles)
    return mutated_G, total_time(mutated_G)

def day_09():
    G = parse("day09.txt")
    mutated_G, part_1 = part_1_2(G)
    _, part_2 = part_1_2(mutated_G, True)
    return part_1, part_2

print(day_09())