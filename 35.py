class Stack:
    def __init__(self):
        self.stack = []     #~* empty stack

    #~# empty stack
    def isempty(self):
        return len(self.stack) == 0
        
    #~! push
    def push(self, value):
        self.value = value
        self.stack.append(self.value)

    #~! pop
    def pop (self):
        if len(self.stack)>0:
            print('element poped -->',self.stack.pop())
        else: print('stack empty !')

    #~! seek
    def seek(self):
        if len(self.stack)>0:
            print('top element', self.stack[-1])
        else: print('stack empty !')

    #~! display function
    def display(self):
        if len(self.stack)>0:
            print('stack elements -->', self.stack[::-1])
        else: print('stack empty !')

    #~! length of stack
    def length(self):
        print('size -->', len(self.stack))

#~# driver code
s1 = Stack()           #~! s1 object of class Stack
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