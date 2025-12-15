from itertools import combinations

def solve(A, b):
    for n in range(len(A[0])):
        for i in combinations(A, n):
            sum = [0] * len(b)
            for line in i:
                for j in range(len(b)):
                    sum[j] ^= line[j]
            if sum == b:
                return len(i)


with open('data.txt', 'r') as file:
    square_brackets = []
    tuples = []
    sets = []
    FLAG = 0

    for line in file:
        b = []

        elements = line.split()
        h = 0
        l = 0
        c = 0
        for elem in elements:
            if elem.startswith("(") and elem.endswith(")"):
                l += 1

        for elem in elements:
            if elem.startswith('[') and elem.endswith(']'):
                for i in elem:
                    if i == "#":
                        b.append(1)
                        h += 1
                    if i == ".":
                        b.append(0)
                        h += 1
                A = [[0 for _ in range(h)] for _ in range(l)]
                #print(A)
            elif elem.startswith('(') and elem.endswith(')'):
                nums = elem[1:-1].split(",")
                for n in nums:
                    A[c][int(n)] = 1
                c += 1
        FLAG += solve(A,b)


print(FLAG)
