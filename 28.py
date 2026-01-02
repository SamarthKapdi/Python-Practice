def insertion_sort(arr):
    for i in range(1, len(arr)):
        temp = arr[i]   # declare a temp variable
        j = i - 1       # set j to i-1
        while j >= 0 and arr[j] > temp:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = temp

        
arr = [64, 25, 12, 22, 11]
print(f'unsorted array : {arr}')
insertion_sort(arr)
print(f'sorted array : {arr}')
