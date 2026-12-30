import numpy as np
import polars as pl

def parse(file_name):
    with open(file_name) as file:
        return pl.DataFrame([parse_clue(line) for line in file], infer_schema_length=None)

def parse_clue(line):
    match line.split():
        case a, "is", "at", c:                return {"0": parse_pos(c), a: 1}
        case a, "is", c, "from", b:           return {"0": parse_pos(c), a: 1, b: -1}
        case a, "is", "between", b, "and", c: return {"0": [0, 0], a: 2, b: -1, c: -1}

def parse_pos(coord):
    return [int(n) for n in coord.strip("()").split(",")]
        
def part_1(X, A):
    return np.rint(X[A.columns.index("SHOVEL")])

def part_2(X, A):
    return np.rint(X[A.columns.index("X")])

def day_07():
    A = parse("day07.txt").fill_null(0)
    y = np.stack(A.drop_in_place("0"))
    X = np.linalg.lstsq(A, y)[0]
    return part_1(X, A), part_2(X, A)

print(day_07())