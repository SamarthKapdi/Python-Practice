print('Samarth Kapdi, 0863CS231141')

# Take array input from user
arr = eval(input('enter the elements of array :'))
print(f'unsorted array : {arr}')

# Quick Sort function using mid element as pivot
def quick_sort(arr, low, high):
    if low < high:
        # Find mid element
        pivot = arr[(low + high) // 2]
        # Assign left and right pointer
        left = low
        right = high
        # Loop
        while left <= right:
            while arr[left] < pivot:
                left = left + 1
            while arr[right] > pivot:
                right = right - 1
            # Condition to swap
            if left <= right:
                arr[left], arr[right] = arr[right], arr[left]
                left = left + 1
                right = right - 1
        # Recursive calls
        quick_sort(arr, low, right)
        quick_sort(arr, left, high)

# Call quick_sort and print result
quick_sort(arr, 0, len(arr)-1)
print(f'sorted array : {arr}')
