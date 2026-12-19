class LibraryBook:
    def __init__(self,title,author,is_borrowed = False,borrow = None):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
        self.borrower = borrow

    def borrow(self,member_name):
        if self.is_borrowed == True:
            raise ValueError("Book is already borrower")
        if not member_name.strip():
            raise ValueError("Member name cannot be empty.")

        self.is_borrowed = True
        self.borrower = member_name.strip()

    def return_book(self):
        if self.borrower == None:
            raise ValueError("Not Currently borrowed.")
        else:
            self.is_borrowed = False
            self.borrower = None