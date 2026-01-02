def quick_sort(arr, low, high):
    #find mid element
    pivot = arr[(low + high) // 2]
    if low < high:
        #find mid element
        pivot = arr[(low + high) // 2]
        #assign left and right pointer
        left = low
        right = high
       #loop
        while left<=right:
            #if left less than pivot
            while arr[left] < pivot:
                left += 1
            #if right greater than pivot
            while arr[right] > pivot:
                right -= 1
            #if left less than equal to right
            if left <= right:
                #swap
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1

        quick_sort(arr, low, right)
        quick_sort(arr, left, high)

arr = eval(input("Enter list elements: "))
print(f'unsorted array: {arr}')
quick_sort(arr, 0, len(arr) - 1)
print(f'sorted array: {arr}')