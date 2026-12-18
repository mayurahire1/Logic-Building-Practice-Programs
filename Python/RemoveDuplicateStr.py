str = "programming"

result = ""

for ch in str:
    if ch not in result:
        result += ch

print(result)