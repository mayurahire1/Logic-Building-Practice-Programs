# Check whether number is prime or not

def isPrime(no):
    prime = True

    for i in range(2, (no//2) + 1):
        if no % i == 0:
            prime = False
            break

    return prime

def main():
    value = int(input("Enter a number : "))

    result = isPrime(value)

    if result:
        print("Number is prime")
    else:
        print("Number is not prime")
        
if __name__ == "__main__":
    main()