# Reverse a number

def reverseNumber(n):
    rev = 0

    while n > 0:
        digit = n % 10
        rev = (rev * 10) + digit
        n = n // 10

    return rev

def main():
    value = int(input("Enter a number : "))

    revNum = reverseNumber(value)

    print("Reversed Number : ", revNum)

if __name__ == "__main__":
    main()