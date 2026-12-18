str = "mayur"

v=0
c = 0

for ch in str:
    if ch in 'aeiou':
        v= v+1
    else:
        c = c+1

print(c)
print(v)