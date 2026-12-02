import itertools as it
from collections import deque


def count(program, to_rotate) -> int:
    counter = 0
    for i in program:
        inner_counter = 0
        for l in it.cycle(to_rotate):
            counter += 1
            inner_counter += 1
            if i == l:
                to_rotate.rotate(-inner_counter)
                break
    return counter


def rearrange_program(program: str) -> str:
    rearranged = deque(sorted(program, key=lambda x: -original_cycle.index(x)))
    while rearranged[-1] == "r":
        rearranged.rotate(1)
    return "".join(rearranged)


original_cycle = "roygbv"

with open("data/day_02.txt") as f:
    program = f.read().splitlines()[0]


to_rotate = deque(original_cycle)
to_rotate.rotate(-1)
print(f"Program: {program}")
print(count(program, to_rotate))

to_rotate = deque(original_cycle)
to_rotate.rotate(-1)
rearranged_program = rearrange_program(program)
print(f"Rearranged program: {rearranged_program}")
print(count(rearranged_program, to_rotate))
