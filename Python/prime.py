def main():
    n = 5
    is_prime = True

    if n <= 1:
        is_prime = False
        
    else:
        for i in range(2, (n//2)+1):
            if n % i == 0:
                is_prime = False
                break

    if is_prime == True:
        print("Number is prime")
    else:
        print("Number is not prime")

if __name__ == "__main__":
    main()