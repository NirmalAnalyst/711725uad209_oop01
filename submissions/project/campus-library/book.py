from item import Item


class Book(Item):

    def __init__(self, title, author, days):
        super().__init__(title, author)
        self.days = days

    def loan_days(self):
        return self.days * 14

    @classmethod
    def from_line(cls, line):
        title, author, days = line.split(";")
        return cls(title, author, int(days))