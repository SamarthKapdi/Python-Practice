print('Samarth Kapdi, 0863CS231141')
def insertion_sort(arr):
    for i in range(1, len(arr)):
        temp = arr[i]  # declare a temp variable
        j = i - 1      # set j to i-1
        while j >= 0 and arr[j] > temp:  # check condition temp should be smaller
            arr[j + 1] = arr[j]         # insert value at i which will be j+1
            j = j - 1                   # decrement the value of j to check previous element
        arr[j + 1] = temp               # now insert temp to j+1, since j is always found at j-1

arr = [64, 25, 12, 22, 11]
print(f'unsorted array : {arr}')
insertion_sort(arr)
print(f'sorted array : {arr}')

