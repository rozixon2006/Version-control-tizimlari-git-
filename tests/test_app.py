import unittest
from src.app import list_books, borrow_book, return_book, BOOKS_DB

class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.original = [book.copy() for book in BOOKS_DB]

    def tearDown(self):
        BOOKS_DB[:] = [book.copy() for book in self.original]

    def test_list_available_books(self):
        self.assertEqual(len(list_books(include_unavailable=False)), 2)

    def test_borrow_available_book(self):
        self.assertTrue(borrow_book(1))
        self.assertFalse(borrow_book(1))

    def test_return_borrowed_book(self):
        self.assertTrue(return_book(3))
        self.assertTrue(next(b for b in BOOKS_DB if b["id"] == 3)["available"])

    def test_unknown_book(self):
        self.assertFalse(borrow_book(999))
        self.assertFalse(return_book(999))

if __name__ == "__main__":
    unittest.main(verbosity=2)
