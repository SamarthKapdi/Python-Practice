# Program for Library and Student Management System using Python Classes and Objects
# Print student details just above input
print('Samarth Kapdi, 0863CS231141')  

class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
        print(f'Book "{book}" added to library.')
    def show_books(self):
        print('Books in library:')
        for book in self.books:
            print(book)
    def issue_book(self, book, student):
        if book in self.books:
            self.books.remove(book)
            student.borrowed_books.append(book)
            print(f'Book "{book}" issued to {student.name}.')
        else:
            print(f'Book "{book}" not available.')
    def return_book(self, book, student):
        if book in student.borrowed_books:
            student.borrowed_books.remove(book)
            self.books.append(book)
            print(f'Book "{book}" returned by {student.name}.')
        else:
            print(f'{student.name} does not have book "{book}".')

class Student:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
    def show_borrowed(self):
        print(f'{self.name} has borrowed: {self.borrowed_books}')

# Demonstration
lib = Library()
lib.add_book('Python Basics')
lib.add_book('Data Structures')
lib.add_book('Algorithms')
lib.show_books()

stu = Student(input('Enter student name: '))
lib.issue_book('Python Basics', stu)
stu.show_borrowed()
lib.show_books()
lib.return_book('Python Basics', stu)
stu.show_borrowed()
lib.show_books()
