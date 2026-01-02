class Queue :
    def __init__(self):
        self.queue = []

    def isempty(self):
        return len(self.queue) == 0

    def enqueue(self, value):
        self.value = value
        self.queue.append(self.value)

    def dequeue(self):
        if not self.isempty():
            print('element poped :', self.queue.pop(0))
        else:
            print('queue is empty !')

    def size(self):
        print('size -->', len(self.queue))

    def front(self):
        print('front element -->', self.queue[0]) 

    def rear(self):
        print('rear element -->', self.queue[-1])

    def display(self):
        if not self.isempty():
            for a in self.queue:
                print(a, end=' | ')
        else:
            print('queue is empty !')
        print()


print('Samarth Kapdi| 0863CS231141')
q1 = Queue()
q1.display()
q1.dequeue()
q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)
q1.enqueue(40)
q1.enqueue('Hello')
q1.enqueue(50)
q1.dequeue()
q1.front()
q1.rear()
q1.display()
q1.size()