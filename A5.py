grid = []
rows, columns = map(int, input().split())

for i in range(rows):
    grid.append(list(input()))

y, x, new_color = map(int, input().split())
x -= 1;y -= 1; new_color = str(new_color)
old_color = grid[y][x]; grid[y][x] = new_color
pixels_to_compute = []
if not new_color == old_color: pixels_to_compute.append((x,y))

def check_for_neighbors_of_same_color(x : int, y : int):
    pixels_to_check = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
    for x,y in pixels_to_check:
        if -1<x<columns and -1<y<rows and grid[y][x] == old_color:
            grid[y][x] = new_color
            pixels_to_compute.append((x,y))

while pixels_to_compute:
    x,y = pixels_to_compute.pop()
    check_for_neighbors_of_same_color(x,y)

for row in grid:
    print("".join(row))