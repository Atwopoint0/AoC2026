import re
from itertools import repeat
from functools import reduce

OPERATIONS = [
    (r"(\d)",       lambda f: lambda v: v * 10 + int(f[1])),
    (r"\*(\d)",     lambda f: lambda v: v * int(f[1])),
    (r"/(\d)",      lambda f: lambda v: v // int(f[1])),
    (r"(\d)->(\d)", lambda f: lambda v: int(str(v).replace(f[1], f[2]))),
    (r"oct",        lambda f: lambda v: int(f"{v:o}")),
    (r"bksp",       lambda f: lambda v: v // 10),
]

def press(label):
    for pattern, op in OPERATIONS:
        if match := re.fullmatch(pattern, label):
            return op(match)

def parse(file_name):
    with open(file_name) as file:
        return [press(label[1:-1]) for label in file.read().split()]

def step(values, buttons):
    return {op(v) for v in values for op in buttons}

def part_1(buttons):
    return sum(reduce(step, repeat(buttons, 3), {0}))

def part_2(buttons, limit=10000):
    visited = {0}
    frontier = {0}
    while frontier:
        frontier = {n for n in step(frontier, buttons) if n < limit} - visited # Difference
        visited |= frontier # Union
    return sum(visited)

def day_05():
    buttons = parse("day05.txt")
    return part_1(buttons), part_2(buttons)

print(day_05())