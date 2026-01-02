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

    def issue_book(self, title, user):
        if self.books.get(title, 0) > 0:
            self.books[title] -= 1
            print(f'Book "{title}" issued to {user}')
            self.transactions.append(['Issue', title, user])
        else:
            print(f'"{title}" is not available')

    def return_book(self, title, user):
        self.books[title] = self.books.get(title, 0) + 1
        print(f'Book "{title}" returned by {user}')
        self.transactions.append(['Return', title, user])

    def library_type(self):
        print('General Library')

    def passbook(self):
        print('-----------------------------')
        print('         Passbook            ')
        print('-----------------------------')
        print('S.No   Type     Book        User/Copies')
        print('-----------------------------')
        for i, (typ, title, info) in enumerate(self.transactions, 1):
            print(f'{i:<6}{typ:<9}{title:<12}{info}')
        print('-----------------------------')
        print('Current Books:')
        for title, copies in self.books.items():
            print(f'{title}: {copies} copies')

# Example usage
lib = Library('City Central')
lib.info()
lib.add_book('Python Programming', 3)
lib.add_book('Data Science', 2)
lib.info()
lib.issue_book('Python Programming', 'Samarth Kapdi')
lib.issue_book('Data Science', 'Rohit')
lib.return_book('Python Programming', 'Samarth Kapdi')
lib.library_type()
lib.passbook()