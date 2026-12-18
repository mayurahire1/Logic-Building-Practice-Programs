numbers = [10, 20, 30, 40, 50, 60, 70]
target = 50

low = 0
high = len(numbers) - 1

while low <= high:
    mid = (high+low)//2

    if numbers[mid] == target:
        print("Target found")
        break
    elif numbers[mid] > target:
        high = mid-1
    else:
        low = mid+1
