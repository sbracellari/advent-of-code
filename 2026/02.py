from util import read_file

waypoints: str =  "_roygbv"
weighted_waypoints: str = "_rvbgyo" 
program: str = read_file("2026/input/02.txt")
rearranged_program: str = "".join(sorted(program, key=lambda p: weighted_waypoints.find(p)))

def dist(d: int, waypoints: str, program: str) -> int:
  for p1, p2 in zip(program, program[1:]):
    if (p1 == p2): d += 6
    else: d += ((waypoints.find(p2) - waypoints.find(p1)) % 6)
  return d

print("p1", dist((waypoints.find(program[0])-1) % 6, waypoints, program))
print("p2", dist(6, waypoints, rearranged_program))
