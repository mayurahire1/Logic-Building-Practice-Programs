# Linear Search

def LinearSearch(data, key):
    for i in range(len(data)):
        if data[i] == key:
            return i
        
    return -1

def main():
    data = []

    n = int(input("Enter no. of elements : "))

    print("Enter the elements : ")
    for i in range(n):
        num = int(input())
        data.append(num)

    key = int(input("Enter the key you want to search :"))

    idx = LinearSearch(data, key)

    if idx != -1:
        print("Element found at position :", (idx + 1))
    else:
        print("Element not found")
        
if __name__ == "__main__":
    main()