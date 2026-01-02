print('Samarth Kapdi, 0863CS231141')

# Lambda function is a function with only one expression
add = lambda n1=1, n2=1, n3=1: n1 + n2 + n3
print('Lambda add(10, 20, 30):', add(10, 20, 30))

# Lambda for square
sq = lambda n1: n1 * n1
print('Lambda square(25):', sq(25))

# Lambda for greater value
greater = lambda a, b: a if a > b else b
print('Lambda greater(9, 6):', greater(9, 6))

# Lambda with map to square a list
l1 = [5, 6, 8, 9, 7]
r = list(map(lambda x: x * x, l1))
print('Lambda map square:', r)

# *args demonstration (variable number of arguments)
def show_args(*args):
    print('Arguments:', args)
show_args(1, 2, 3, 'hello')
show_args('a', 'b', 'c')

# **kwargs demonstration (variable number of keyword arguments)
def show_kwargs(**kwargs):
    print('Keyword arguments:', kwargs)
show_kwargs(a=10, b=20, name='Samarth')
show_kwargs(x=1, y=2, z=3)


