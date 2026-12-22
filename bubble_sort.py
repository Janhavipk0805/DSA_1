# Q.3 WAP to accept array elements from user and perform following operations
# A. Create Bubble_Sort function to sort given array
# B. Create Binary_Search function to search any elements in the data set


#A. Bubble Sort
#Bubble Sort function
def Bubble_Sort(arr):
    n = len(arr)

    # Compare neighbouring elements
    for i in range(n):
        for j in range(0,n-i-1):
            # Swap if first element is greater
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr

# Accept from user
arr = []

elements = input("Enter array elements: ").split()

for i in elements:
    arr.append(i)

print("Array:", arr)
print("Bubble Sort's Sorted Array:",Bubble_Sort(arr))

