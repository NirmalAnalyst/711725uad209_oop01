from errors import LibraryError, NotAvailableError, LimitReachedError
from loan import Loan


class Library:

    def __init__(self, name):
        self.name = name
        self._items = []

    def add(self, item):
        self._items.append(item)

    def lend(self, title, member):

        # Step 1: Find the requested item
        item = None

        for book in self._items:
            if book.title == title:
                item = book
                break

        if item is None:
            raise LibraryError(f"No book called {title}")

        # Step 2: Check borrowing limit
        if not member.can_borrow():
            raise LimitReachedError(
                f"{member.name} has reached the limit of {member.limit}"
            )

        # Step 3: Check availability
        if not item.borrow():
            raise NotAvailableError(
                f"{title} is not available"
            )

        # Step 4: Record borrowed item
        member.record(item)

        # Step 5: Create and return loan record
        return Loan(
            title,
            member.name,
            item.loan_days()
        )