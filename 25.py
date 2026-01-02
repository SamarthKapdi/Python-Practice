#lambda function
#  lambda function is function with name lambda
# it has only one expression
# mostly used with map(), sort(), filter()

#def add (n1, n2):
#    return n1+n2


add = lambda n1, n2, n3: n1+n2+n3
print(add(10,20,30))

sq = lambda n1: n1*n1
print(sq(25))

greater = lambda a, b: a if  a>b else b
print(greater(9, 6))

l1 = [5,6,8,9,7]
r = list(map(lambda x: x*x, l1))
print(r)