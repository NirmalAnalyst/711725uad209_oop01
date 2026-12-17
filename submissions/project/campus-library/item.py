from abc import ABC, abstractmethod


class Item(ABC):

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    @abstractmethod
    def loan_days(self):
        pass

    def borrow(self):
        if self.available:
            self.available = False
            return True

        return False