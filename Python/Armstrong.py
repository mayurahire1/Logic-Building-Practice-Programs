n = 154
temp = n

count = 0
while temp > 0:
    count += 1
    temp = temp // 10

temp = n
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit ** count
    temp = temp // 10

if n == sum:
    print("Palindrom")
else:
    print("not plaindrome")