def parse(file_name):
    with open(file_name) as file:
        file.read().split('Room "')


DIRS = L, R, U, D = -1, 1, -1j, 1j
parse = lambda M: {c+r*D: x for r,l in enumerate(M)
                            for c,x in enumerate(l) if x != '#'}

recs, muns = {}, {}
for chunk in open('day12.txt').read().split('Room "')[1:]:
    name, *lines = chunk.split()
    N = len(lines[0])

    recs[name[0]] = parse(lines[:N])
    muns[name[0]] = parse(lines[N:])


doors = {d: N // 2 * (R + D + d) for d in DIRS}
steps = {'.': {d: {e: 1 for e in DIRS if e != d} for d in DIRS}}


def flatten(room, doors, steps, dir):
    dist, todo = {}, [(doors[dir], dir, 0)]

    for pos, dir, cost in todo:
        if (pos, dir) not in dist:
            dist[pos, dir] = cost

            if pos in room:
                for e, c in steps[room[pos]][dir].items():
                    todo += [(pos+e, -e, cost+c)]

    return {e: dist[p+e, -e] for e, p in doors.items()
                              if (p+e, -e) in dist}


for rooms in [muns] + [recs] * 9:
    steps = {room: {dir: flatten(rooms[room], doors, steps, dir)
                         for dir in DIRS} for room in rooms}

print(steps['T'][L][R] - 1)