n = int(input())

seen  = {}
for _ in range(n):
    str = input()
    key = "".join(sorted(str))

    if key not in seen:
        seen[key] = []
    seen[key].append(str)

print(len(seen))
for res in seen.values():
    print(len(res))
    for x in res:
        print(x)
