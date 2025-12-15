data = open('data.txt','r').read().split('\n')
data.pop(-1)

grid = []
for line in data: 
    print(line)
    grid.append(line)

position_v = [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]

COUNT = 0

def count(x,y, arr):
    global new_grid
    internal_count = 0
    ans = 0
    for vec in position_v:
        x_2, y_2 = x+vec[0], y+vec[1]
        if x_2 < 0 or y_2 < 0 or x_2 >= len(arr[0]) or y_2 >= len(arr):
            continue
        elif arr[x_2][y_2] == arr[x][y]:
            internal_count += 1
    if internal_count < 4:
        ans += 1
        new_grid[x][y] = "."
    else:
        new_grid[x][y] = arr[x][y]
    return ans

while True:
    part_ans = 0
    new_grid = [["."] * len(grid[0]) for _ in range(len(grid))]
    for y in range(len(grid)):
        for x in range(len(line)):
            if grid[y][x] == "@":
                part_ans += count(y,x,grid)
    new_grid = ["".join(line) for line in new_grid]
    grid = new_grid

    if part_ans == 0:
        break
    COUNT += part_ans

print("COUNT", COUNT)
