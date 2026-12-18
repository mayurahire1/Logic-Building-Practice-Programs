str = "programming"

freq = {}

for ch in str:
    if ch in freq:
        freq[ch] +=1
    else:
        freq[ch] = 1

for ch in str:
    if freq[ch] == 1:
        print("First non repeating char is : ", ch)
        break

else:
    print("No non repeating character")