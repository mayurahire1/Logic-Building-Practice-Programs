list = [1,2,3,5,6,7]

n = len(list) + 1

total = (n * (n+1)) // 2
actual = sum(list)

missing = total - actual

print(missing)