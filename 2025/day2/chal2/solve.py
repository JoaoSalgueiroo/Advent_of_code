import math

with open("data.txt", "r") as f:
    content = f.read().split(",")

def divide_intervals(v, max):
    intervals = []
    exp = int(math.log(v,10))
    i = v
    while True:
        cpy = i
        i = 10**(exp+1)
        if i > max:
            intervals.append([cpy,max])
            break
        intervals.append([cpy,i-1])
        exp += 1
    return intervals

def find_divisors(v):
    l = len(v)
    divisors = []
    i = 2
    while i <= l:
        if l%i == 0:
            divisors.append(i)
        i+=1
    return divisors

def solver(v, max):
    response = []
    divisors_of_v = find_divisors(v)
#    print("DIVISORS:", divisors_of_v)
    for i in divisors_of_v:
        fin = int((len(v)/i))
        init = v[0:fin]
        while True:
            ans = init * i
#            print("V:", v)
#            print("MAX:",max) 
#            print("ANSWER:", ans)
#            print("DIVISOR:", i)
#              print("----------------")
#            input()
            if int(ans) <= max and int(ans) >= int(v):
                if int(ans) not in response:
                    response.append(int(ans))
                init = str(int(init)+1)            
            elif int(ans) > max:
                break
            elif int(ans) < int(v):
                init = str(int(init)+1)
                continue
    part_flag = 0
    for i in response:
        part_flag += i
    return part_flag


flag = 0
for value in content:
    v = int(value.split("-")[0])
    max = int(value.split("-")[1].strip())
    intervals = divide_intervals(v, max)
    for interval in intervals:
        flag +=solver(str(interval[0]), int(interval[1]))
    #flag += solver(v,int(max))

print(flag)
