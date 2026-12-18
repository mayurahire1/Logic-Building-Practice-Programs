sentence = "Python is a powerful programming language"

words = sentence.split()

longest = ""

for word in words:
    if len(word) > len(longest):
        longest = word

print(longest ,":",len(longest))


