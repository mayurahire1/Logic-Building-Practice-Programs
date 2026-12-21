# Check whether number is palindrome or not

def isPalindrome(n):
    rev = 0
    temp = n

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    return temp == rev

def main():
    value = int(input("Enter a number : "))

    result = isPalindrome(value)

    if result:
        print("Number is palindrome")
    else:
        print("Number is not palindrome")

if __name__ == "__main__":
    main()