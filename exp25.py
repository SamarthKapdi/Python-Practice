print('Samarth Kapdi, 0863CS231141')

class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}  # {book_title: copies}
        self.transactions = []  # [("Issue"/"Return", book_title, user)]

    def info(self):
        print('-----------------------------')
        print(f'         {self.name} Library         ')
        print('-----------------------------')
        print('Books Available:')
        for title, copies in self.books.items():
            print(f'{title}: {copies} copies')
        print('-----------------------------')

    def add_book(self, title, copies=1):
        self.books[title] = self.books.get(title, 0) + copies
        print(f'Added {copies} copies of "{title}"')
        self.transactions.append(['Add', title, copies])

    def issue_book(self, title, student):
        if self.books.get(title, 0) > 0:
            self.books[title] -= 1
            student.borrowed_books.append(title)
            print(f'Book "{title}" issued to {student.name}')
            self.transactions.append(['Issue', title, student.name])
        else:
            print(f'"{title}" is not available')

    def return_book(self, title, student):
        if title in student.borrowed_books:
            student.borrowed_books.remove(title)
            self.books[title] = self.books.get(title, 0) + 1
            print(f'Book "{title}" returned by {student.name}')
            self.transactions.append(['Return', title, student.name])
        else:
            print(f'{student.name} does not have book "{title}".')

    def library_type(self):
        print('General Library')

    def passbook(self):
        print('-----------------------------')
        print('         Passbook            ')
        print('-----------------------------')
        print(f'{'S.No':<6} {'Type':<8} {'Book':<20} {'User/Copies':<12}')
        print('-----------------------------')
        for i, (typ, title, info) in enumerate(self.transactions, 1):
            print(f'{i:<6} {typ:<8} {title:<20} {str(info):<12}')
        print('-----------------------------')
        print('Current Books:')
        for title, copies in self.books.items():
            print(f'{title}: {copies} copies')

class Student:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
    def show_borrowed(self):
        print(f'{self.name} has borrowed: {self.borrowed_books}')

# Demonstration
lib = Library('City Central')
lib.info()
lib.add_book('Python Programming', 3)
lib.add_book('Data Science', 2)
lib.info()

stu = Student(input('Enter student name: '))
lib.issue_book('Python Programming', stu)
lib.issue_book('Data Science', stu)
stu.show_borrowed()
lib.info()
lib.return_book('Python Programming', stu)
stu.show_borrowed()
lib.info()
lib.library_type()
lib.passbook()
