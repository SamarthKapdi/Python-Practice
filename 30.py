def quick_sprt(arr, low, high):
   if len(Arr) < = 1:
      return arr
    else:
      pivot = arr[0]
      less = [x for x in arr[1:] if x <= pivot]
      greater = [x for x in arr[1:] if x > pivot]
      return quick_sort(less) + [pivot] + quick_sort(greater)
   