arr = [1, 2, 3, 4, 2, 5, 3]
seen = set()

for num in arr:
    if num in seen:
        print(num)
        break
    seen.add(num)