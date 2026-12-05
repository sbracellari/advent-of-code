from util import read_file

map: list[str] = read_file("2026/input/03.txt").split("\n")
dim: int = len(map)

def check_corners(y: int, x: int, slope: int) -> int:
  squares = 0
  for dist in range(1, dim):
    if ((y + dist + slope) < dim and (x + dist) < dim and x - slope >= 0):
      if (all(x == "#" for x in [map[y+slope][x+dist], map[y+dist][x-slope], map[y+dist+slope][x+dist-slope]])):
        squares += 1
  return squares

def count_squares(m: list[str], check_diagonals: bool = False) -> int:
  squares = 0
  for y in range(dim):
    for x in range(dim):
      if (m[y][x] == "#"):
        for slope in range(dim if check_diagonals else 1):
          squares += check_corners(y, x, slope) 
  return squares

print("p1", count_squares(map))
print("p2", count_squares(map, check_diagonals=True))