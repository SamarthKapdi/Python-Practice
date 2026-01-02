print('Samarth Kapdi, 0863CS231141')

def merge_sort(arr):
    # stop recursion if array has 1 or 0 elements
    if len(arr) > 1:
        mid = len(arr) // 2  # find mid element
        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)  # recursion
        merge_sort(right)  # recursion

        i = j = k = 0

        # merge left and right arrays
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]  # insert left element
                i += 1
            else:
                arr[k] = right[j]  # insert right element
                j += 1
            k += 1

        # insert remaining elements from left array
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # insert remaining elements from right array
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

arr = eval(input('enter the elements :'))  # Example: [64, 25, 12, 22, 11]
print('unsorted element :', arr)
merge_sort(arr)
print('sorted element :', arr)

