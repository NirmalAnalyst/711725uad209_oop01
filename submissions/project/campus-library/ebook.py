from item import Item


class EBook(Item):

    def __init__(self, title, author, days):
        super().__init__(title, author)
        self.days = days

    def loan_days(self):
        return self.days + 2