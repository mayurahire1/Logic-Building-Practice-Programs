# Check whether number is perfect or not

def isPerfect(No):
    sum = 0

    for i in range(1, (No//2) + 1):
        if No % i == 0:
            sum = sum + i

    if sum == No:
        return True
    else:
        return False

def main():
    value = int(input("Enter a number : "))

    result = isPerfect(value)

    if result:
        print("Perfect Number")
    else:
        print("Not a perfect number")

if __name__ == "__main__":
    main()
