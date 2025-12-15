with open("data.txt", "r") as f:
    contents = f.readlines()

before = []
for i in range(len(contents[0])):
    if contents[0][i] == "S":
        before.append(1)
    else:
        before.append(0)

for y in range(1, len(contents)):
    cur = [0] * len(contents[0])
    for x in range(len(contents[0])):
        if contents[y][x] == "^":
            cur[x-1] += before[x]
            cur[x+1] += before[x]
        else:
            cur[x] += before[x]
    before = cur

print(sum(cur))
