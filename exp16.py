print('Samarth Kapdi, 0863CS231141')
print('''
---------------------
    lets play game
---------------------
p --> rock
r --> paper
s --> scissor

rules
r --- s  r wins
p --- r  p wins
s --- p  s wins
---------------------
''')

u1 = input('u1 enter your choice r/p/s : ')
u2 = input('u2 enter your choice r/p/s : ')

# draw condition
if u1 == u2 :
     print('draw !!!')
# user 1 win condition
elif u1 == 'r' and u2 == 's':
     print('user 1 wins')
elif u1 == 'p' and u2 == 'r':
     print('user 1 wins')
elif u1 == 's' and u2 == 'p':
     print('user 1 wins')
# user 2 win condition
elif u2 == 'r' and u1 == 's':
     print('user 2 wins')
elif u2 == 'p' and u1 == 'r':
     print('user 2 wins')
elif u2 == 's' and u1 == 'p':
     print('user 2 wins')
# invalid choices
else:
     print('invalid choice !!')


