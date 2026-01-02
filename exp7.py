print('Samarth Kapdi, 0863CS231141')
def selection_sort(arr):
    # set i pointer to 0 and j to i+1
    for i in range(len(arr)):
        min = i
        for j in range(i+1, len(arr)):
            # small condition
            if arr[j] < arr[min]:
                min = j
        arr[i], arr[min] = arr[min], arr[i]

arr = [64,25,12,22,11]
print(f'unsorted array : {arr}')
selection_sort(arr)
print(f'sorted arrar :{arr}')

