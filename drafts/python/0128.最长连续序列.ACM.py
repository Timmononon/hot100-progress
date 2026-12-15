n = int(input())
nums = list(map(int,input().split()))

seen = set(nums)
maxlen = 0

for x in seen:
    if x-1 not in seen:
        start = x
        len = 1
        while x+1 in seen:
            len +=1
            start+=1
        maxlen=max(maxlen,len)
print(maxlen)
