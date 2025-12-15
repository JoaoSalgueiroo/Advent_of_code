with open("data.txt", "r") as f:
    f_content = f.read()
    intervals = f_content.split("\n\n")[0].splitlines()
    intervals.sort(key = lambda x: int(x.split("-")[0]))

FLAG = 0

counter = int(intervals[0][0]) -1
for interval in intervals:
    max = int(interval.split("-")[1])
    min = int(interval.split("-")[0])
    if counter > max:
        continue
    if counter == min:
        FLAG += max - counter
    elif counter > min:
        FLAG += max - counter 
    elif counter < min:
        FLAG += max - min +1
    counter = max

print(FLAG)
