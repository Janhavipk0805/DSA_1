#1. Sort the following data using merge sort algorithm [28,17,44,5,10,81,11]
#Merge sort program
def merge_sort(arr):

    # if array has only one element/number, no need to sort it
    if len(arr) <= 1:
        return arr

    # find middle position
    mid = len(arr) //2

    # Divide array into two parts(left and right)
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    #Merge both sorted parts
    result = [] # create an empty list to store sorted numbers
    i = 0
    j = 0

    while i <len(left) and j <len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Add remaining parts
    result.extend(left[i:])
    result.extend(right[j:])

    return result
# Given array
arr = [28,17,44,5,10,81,11]

print("Original array:",arr)
print("Sorted array:",merge_sort(arr))