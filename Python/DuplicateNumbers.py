numbers = [10, 20, 30, 10, 40, 20, 50]

freq = {}
duplicate=[]

for i in numbers:
    if i in freq:
        freq[i] += 1
        if freq[i] == 2:
            duplicate.append(i)
    else:
        freq[i] = 1

print(duplicate)