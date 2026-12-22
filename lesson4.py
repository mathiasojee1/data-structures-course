# linear search

numbers = [10, 25, 20, 30, 45, 50]

target = int(input("enter target value:"))

for i in range(len(numbers)):
    if numbers[i] == target:
        print("target number found at index:", i)
        break

    else: 
        print("element not found.")

# binary search

numbers1 = [10, 20, 30, 40, 50, 60]

target1 = int(input("enter target value:"))

low = 0
high = len(numbers1) - 1
found = False

while low <= high:
    mid = (low + high) // 2
    if numbers1[mid] == target1:
        print("target found at index: ", mid)
        found = True
        break

    elif target1 < numbers1[mid]:
        high = mid - 1

    else:
        low = mid + 1

if not found:
    print("element not found")


