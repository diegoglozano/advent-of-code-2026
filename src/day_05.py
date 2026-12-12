import re
import itertools as it

from functools import lru_cache

@lru_cache
def translate(value: int, button: str) -> int:
    if new := re.fullmatch(r"\[(\d{1})\]", button):
        new = int(new.group(1))
        return int(f"{value}{new}") if value != 0 else new
    elif new := re.fullmatch(r"\[\*(\d{1})\]", button):
        new = int(new.group(1))
        return value * new
    elif new := re.fullmatch(r"\[\/(\d{1})\]", button):
        new = int(new.group(1))
        return value // new
    elif new := re.fullmatch(r"\[(\d{1})\-\>(\d{1})\]", button):
        new_a = new.group(1)
        new_b = new.group(2)
        return int(str(value).replace(new_a, new_b))
    elif re.fullmatch(r"\[oct\]", button):
        return int(oct(value)[2:])
    elif re.fullmatch(r"\[bksp\]", button):
        return value // 10
    else:
        raise Exception("wrong pattern")


with open("data/day_05.txt") as f:
    buttons = f.read().splitlines()[0].split(" ")

numbers = set()
for i in range(1, 4):
    for comb in it.product(buttons, repeat=i):
        value = 0
        for button in comb:
            value = translate(value, button)
        numbers.add(value)


print(sum(numbers))
