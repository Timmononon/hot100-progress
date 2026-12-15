n = int(input())

seen  = {}
for _ in range(n):
    str = input()
    key = "".join(sorted(str))

    if key not in seen:
        seen[key] = []
    seen[key].append(str)

print(len(seen))
for x in seen.values():
