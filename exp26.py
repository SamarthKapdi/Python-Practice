print('Samarth Kapdi, 0863CS231141')
class Stack:
    def __init__(self):
        self.stack = []     # empty stack

    # empty stack
    def isempty(self):
        return len(self.stack) == 0
    
    # push
    def push(self, value):
        self.value = value
        self.stack.append(self.value)
        print(f'Pushed {value} to stack.')

    # pop
    def pop(self):
        if len(self.stack) > 0:
            print('Popped element -->', self.stack.pop())
        else:
            print('Stack empty !')

    # seek
    def seek(self):
        if len(self.stack) > 0:
            print('Top element', self.stack[-1])
        else:
            print('Stack empty !')

    # display function
    def display(self):
        if len(self.stack) > 0:
            print('Stack elements -->', self.stack[::-1])
        else:
            print('Stack empty !')

    # length of stack
    def length(self):
        print('Size -->', len(self.stack))

# driver code
s1 = Stack()           # s1 object of class Stack
s1.display()
s1.pop()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push('hello')
s1.push(40)
s1.pop()
s1.seek()
s1.display()
s1.length()
