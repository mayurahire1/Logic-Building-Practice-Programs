# Sum of factors

def sumOfFactors(iNo):
    iSum = 0

    for i in range(1, (iNo // 2)+1):
        if iNo % i == 0:
            iSum = iSum + i

    return iSum

def main():
    iValue = int(input("Enter a number : "))

    Sum = sumOfFactors(iValue)

    print("Sum of factors: ", Sum)

if __name__ == "__main__":
    main()
