import heapq
from collections import defaultdict
from functools import reduce


counter = defaultdict(int)
with open("data/day_01.txt") as f:
    for l in f:
        counter[int(l)] += 1

print(
    reduce(
        lambda x, y: x * y,
        heapq.nlargest(
            3,
            counter,
            key=counter.get,
        ),
    )
)

print(
    reduce(
        lambda x, y: x * y,
        heapq.nsmallest(
            3,
            counter,
            key=counter.get,
        ),
    )
)
