str = "Maharashtra"

freq = {}

for i in str:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

max_count = 0
max_ch = ""

for ch in freq:
    if freq[ch] > max_count:
        max_count = freq[ch]
        max_ch = ch

print(max_ch)
print(max_count)