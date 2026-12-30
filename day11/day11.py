from bisect import bisect_left, bisect_right

IDENTITY = (1, 0) # acc -> 1 * acc + 0
def parse_line(line):
    match line.split():
        case ["acc", "=", "acc", "+", offset, *cond]:
            affine = 1, int(offset)
        case ["acc", "=", offset, "-", "acc", *cond]:
            affine = -1, int(offset)
    match cond:
        case []:
            return float("-inf"), IDENTITY, affine
        case ["if", "acc", ">", lim]:
            return int(lim) + 1, IDENTITY, affine
        case ["if", "acc", "<", lim]:
            return int(lim), affine, IDENTITY

def parse(file_name):
    with open(file_name) as file:
        return [parse_line(line) for line in file]

def part_1(program, acc):
    for cut, below, above in program:
        sign, offset = above if acc >= cut else below
        acc = sign * acc + offset
    return acc

def pullback(bounds, sign, offset):
    # Preimage of a union of half-open intervals under acc -> sign * acc + offset.
    return [sign * (b - offset) + (sign < 0) for b in bounds[::sign]]

def splice(low, high, cut):
    # Boundaries of the set that equals low below cut and high from cut up.
    # Each side's state at the cut is the parity of its boundaries up to there.
    low = low[:bisect_left(low, cut)]
    high = high[bisect_right(high, cut):]
    return low + [cut] * ((len(low) + len(high)) % 2) + high

def part_2(program, target):
    bounds = [target, target + 1]
    for cut, below, above in reversed(program):
        # x in set iff image in set, depends on the side x is on
        bounds = splice(pullback(bounds, *below), pullback(bounds, *above), cut)
    return sum(bounds[1::2]) - sum(bounds[::2])

def day_11():
    program = parse("day11.txt")
    return part_1(program, 2026), part_2(program, 2026)

print(day_11())