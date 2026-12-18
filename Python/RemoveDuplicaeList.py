numbers = [1,2,3,1,2,3,4,5,6,8]

result = []

for i in numbers:
    if i not in result:
        result.append(i)

print(result)