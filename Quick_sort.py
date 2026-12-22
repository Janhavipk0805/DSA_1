# 2. Accept array elements from user and write a quick sort function

# Quick sort program
def quick_sort(arr):

    # if length has 0 or 1 element
    if  len(arr) <=1:
        return arr

    # Select last element as pivot
    pivot = arr[-1]

    # Elements smaller than pivot
    left = [x for x in arr[:-1] if x <= pivot]

    # Elements greater than pivot
    right = [x for x in arr[:-1] if x > pivot]

    # Sort left and right parts
    return quick_sort(left) + [pivot] + quick_sort(right)

# Accept elements from user
arr =input("Enter array elements:").split()
for i in range(len(arr)):
    arr[i] = int(arr[i])

print("Original array:",arr)
print("Sorted Array:",quick_sort(arr))