with open("datatest.txt", "r") as f:
    contents = f.readlines()

nums = []
for line in contents[0:-1]:
    nums.append([int(x) for x in line.split()])

ops = [x for x in contents[-1].split()]
FLAG = 0

for i in range(len(nums[0])):
    using = []

    for j in range(len(nums)):
        using.append(nums[j][i])
    operator = ops[i]

    if operator == "+":
        ans = 0
        for num in using:
            ans += num

    elif operator == "*":
        ans = 1
        for num in using:
            ans *= num
    FLAG += ans 

print(FLAG)
