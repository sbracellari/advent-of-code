from util import read_file
from math import prod

ids: list[str] = read_file("2026/input/01.txt").split("\n")

nums: list[int] = [int(t[0]) for t in sorted([(val, ids.count(val)) for val in set(ids)], key=lambda t: t[1])]

print("p1", prod(nums[-3:]))
print("p2", prod(nums[:3]))