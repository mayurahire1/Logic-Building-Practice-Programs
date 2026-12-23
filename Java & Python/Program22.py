# count number of even and odd elemets from a list

def countEvenOdd(data):
    evenCnt = 0
    oddCnt = 0

    for i in data:
        if i % 2 == 0:
            evenCnt += 1
        else:
            oddCnt += 1

    return evenCnt, oddCnt

def main():
    data = []

    n = int(input("Enter no. of elements : " ))

    print("Enter the elemets : ")
    for i in range(n):
        num = int(input())
        data.append(num)

    even, odd = countEvenOdd(data)

    print("Number of even elements : ", even)
    print("Number of odd elements : ", odd)    

if __name__ == "__main__":
    main()