a = 6
b =6
c = a *1
d = b*1
# here id(object) --> gives the memory address of the object
print(6, id(6))
print(a, id(a))
print(b, id(b))
print(c, id(c))
print(d, id(d))         

#this is why there are no pointers in python
# Python variables reference objects, not raw memory addresses.
x = [1, 2, 3]
y = x
y.append(4)
print(x)  # [1, 2, 3, 4]
# No pointer arithmetic or direct memory access in Python.
