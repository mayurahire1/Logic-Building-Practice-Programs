def main():
    num = 5
    sum = 0

    for i in range(1, num):
        if num % i == 0:
            sum = sum + i

    if num == sum:
        print("Perfect")
    else:
        print("Not perfect")

if __name__ == "__main__":
    main()
