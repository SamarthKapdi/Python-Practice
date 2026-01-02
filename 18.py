# slicing on list
#~# syntax --> list[start : stop : step]
## pos  0   1   2   3   4   5   6
arr = [10, 20, 30, 40, 50, 60, 70]
#*     -7  -6  -5  -4  -3  -2  -1

print(arr[2:6])      ## [30 40 50 60]
print(arr[2:6:2])    ## [30 50]
print(arr[:4])       ## start by default from 0 to 3
print(arr[3:])       ## start from 3 to end position 6
print(arr[::-1])     ## reverse the element
print(arr[-7:-3])    #~# from -7 to -4