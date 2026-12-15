n = int(input())
nums = list(map(int,input().split()))
target = int(input())

seen = {}
res = []
for i in range(n):
    need = target - nums[i]
    if need in seen:
        res.append(seen[need],i)

    seen[numsi[i]] = i
print(len(res))
print(*res)
