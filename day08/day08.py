from math import isqrt

def parse(file_name):
    with open(file_name) as file:
        seed, start, length = [line.split()[-1] for line in file]
    return seed, int(start), int(length)

def char(seed, position):
    while position > len(seed):
        position -= len(seed) # Skip the seed to get generated part
        # Batch k has length k and ends at triangle number k * (k + 1) / 2
        batch = (isqrt(8 * position - 7) + 1) // 2
        batch_end = batch * (batch + 1) // 2
        position = batch + batch_end - position # Reverse k, ..., 2k - 1
    return seed[position - 1]

def part_1_2(seed, start, length):
    return "".join(char(seed, pos) for pos in range(start, start + length))

def day_08():
    seed, start, length = parse("day08.txt")
    return part_1_2(seed, start, length), part_1_2(seed, start + 10**14, length)

print(day_08())