str = "madam"
rev = ""
i = len(str)-1

while i >= 0:
    rev = rev + str[i]
    i -=1

if str == rev:
    print("Palindrome")

else:
    print("Not a palindrome")