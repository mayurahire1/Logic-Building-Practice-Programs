# Calculate sum of digits of a number

def sumOfDigit(n):
    sum = 0

    while n > 0:
        digit = n % 10
        sum = sum + digit
        n = n // 10

    return sum

def main():
    value = int(input("Enter a number : "))

    sum = sumOfDigit(value)

    print("Sum of digits : ", sum)

if __name__ == "__main__":
    main()