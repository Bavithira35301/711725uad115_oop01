from item import Item

class EBook(Item):
    def __init__(self, title, author, days):
        super().__init__(title, author)
        self.days = days

    def borrow(self):
        return True

    def loan_days(self):
        return self.days

    def describe(self):
        return f"{self.title} by {self.author}"