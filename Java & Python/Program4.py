# find factors of a number

def findFactors(iNo):
    for i in range(1,(iNo//2) + 1):
        if iNo % i == 0:
            print(i)

def main():
    iValue = 0

    iValue = int(input("Enter a number : "))

    findFactors(iValue)

if __name__ == "__main__":
    main()