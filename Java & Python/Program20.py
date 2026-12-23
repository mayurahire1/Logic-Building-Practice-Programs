# sum of list elements

def summation(data):
    sum = 0

    for i in data:
        sum = sum + i

    return sum

def main():
    data = []

    n = int(input("Enter no. of elements : "))

    print("Enter array elemets : ")
    for i in range(n):
        num = int(input())
        data.append(num)

    sum = summation(data)

    print("Summation of list elements : ", sum)
if __name__ == "__main__":
    main()