# B. Binary Search
def Binary_Search(arr,key):
    low = 0
    high = len(arr)-1

    while low <= high:
        mid = (low + high)//2

        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            high = mid -1
        else:
            low = mid + 1
    return -1
# Accept array elements
# Accept array elements
arr = []

elements = input("Enter array elements: ").split()

for i in elements:
    arr.append(int(i))

# Sort array first
arr.sort()

print("Sorted array:",arr)

#Accept search element
key = int(input("Enter element to search:"))

result = Binary_Search(arr,key)

if result != -1:
    print("Element found at position:",result +1)
else:
    print("Element not found")