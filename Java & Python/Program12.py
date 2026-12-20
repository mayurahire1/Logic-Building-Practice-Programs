# Count number of digits of a number

def countDigits(No):
    count = 0

    while No > 0:
        count = count + 1
        No = No // 10

    return count

def main():
    value = int(input("Enter a number : "))

    count = countDigits(value)

    print("Number of digits : ", count)

if __name__ == "__main__":
    main()