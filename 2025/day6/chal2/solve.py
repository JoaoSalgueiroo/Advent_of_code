with open("data.txt", "r") as f:
    contents = f.readlines()

ops = [x for x in contents[-1].split()]

FLAG = 0

nums = []
i_op = 0
for i in range(len(contents[0])):
    num = ""
    for j in range(len(contents)-1):
        num += contents[j][i]
    if num.isspace():
        operator = ops[i_op]
        i_op += 1
        if operator == "+":
            ans = 0
            for num in nums:
                ans += num
        elif operator == "*":
            ans = 1
            for num in nums:
                ans *= num
        nums = []
        FLAG += ans
    else:
        nums.append(int(num))

print(FLAG)
