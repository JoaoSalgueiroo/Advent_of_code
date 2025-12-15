import time

def calculate_area(p, q):
    return (abs(p[0] - q[0]) + 1) * (abs(p[1] - q[1]) + 1)

def part2(puzzle_input):
    corners = [list(map(int, line.split(','))) for line in puzzle_input.splitlines()]
    n = len(corners)

    edges = []
    sizes = []

    for i in range(n):
        edges.append(sorted([corners[i], corners[i-1]]))
        for j in range(i+1, n):
            c1, c2 = sorted([corners[i], corners[j]])
            sizes.append((calculate_area(c1, c2), c1, c2))

    edges.sort(reverse=True, key=lambda x: calculate_area(x[0], x[1]))
    sizes.sort(reverse=True)

    for size, (x1, y1), (x2, y2) in sizes:
        y1, y2 = sorted([y1, y2])

        overlap = False
        for ([x3, y3], [x4, y4]) in edges:
            if x4 > x1 and x3 < x2 and y4 > y1 and y3 < y2:
                overlap = True
                break

        if not overlap:
            return size

with open("data.txt", "r") as f:

    print(part2(f.read()))


