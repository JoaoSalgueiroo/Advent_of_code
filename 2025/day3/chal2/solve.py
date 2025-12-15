def maior(s,n):
    if n==0:
       return("")
    num=max(s[:len(s)-n+1])
    num_i = s.find(num)
    return(num+maior(s[num_i+1:],n-1))


data = open('data.txt','r').read().split('\n')
data.pop(-1)
COUNT = 0

for line in data:
    COUNT += int(maior(line,12))
print(COUNT)
