with open("data.txt", "r") as f:
    f_content = f.read()
    intervals = f_content.split("\n\n")[0].splitlines()
    numbers = f_content.split("\n\n")[1].splitlines()
    numbers.sort(key = lambda x: int(x))
    intervals.sort(key = lambda x: -int(x.split("-")[1]))

COUNT = 0
for num in numbers:
    for interval in intervals:
        if int(interval.split("-")[0]) <=int(num) <= int(interval.split("-")[1]):
            COUNT += 1
            break
        elif int(num) > int(interval.split("-")[1]):
            break

print(COUNT)
