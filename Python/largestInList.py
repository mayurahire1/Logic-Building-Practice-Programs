list = [10,20,50,40,30]

largest = list[0]

for i in range(1, len(list)):
    if list[i] > largest:
        largest = list[i]

print(largest)