with open("data.txt", "r") as f:
    content = f.read().split(",")

def solver(v, max):
    response = 0
    r = int(len(v)//2)
    init = v[0:r]
    while True:
        ans = init *2
        if int(ans) <= max and int(ans) >= int(v):
            response += int(ans)
            init = str(int(init)+1)            
#            print("V:", v)
#            print("MAX:",max) 
#            print("ANSWER:", ans)
#            print("----------------")
        elif int(ans) > max:
            break
        elif int(ans) < int(v):
            init = str(int(init)+1)
            continue
    return response

flag = 0
for value in content:
    v = value.split("-")[0]
    max = value.split("-")[1].strip()
    if (len(v) %2) == 1:
        v = "1" + "0" * (len(v))
    if int(v) < int(max):
        flag += solver(v,int(max))

print(flag)
