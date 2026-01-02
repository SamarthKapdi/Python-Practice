# Lambda functions
add = lambda n1=1, n2=1, n3=1 : n1 + n2 + n3
print(add(10, 20, 30))

sq = lambda n1 : n1 * n1
print(sq(25))

greater = lambda a, b : a if a > b else b
print(greater(9, 6))

l1 = [5, 6, 8, 9, 7]
r = list(map(lambda x : x*x , l1))
print(r)

# *args function
def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3, 4, 5))

# **kwargs function
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="New York")