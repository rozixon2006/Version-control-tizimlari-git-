
import unittest
from src.app import list_books, borrow_book, return_book, search_books


class TestLibraryApp(unittest.TestCase):

    def test_list_available_books(self):
        books = list_books(include_unavailable=False)
        self.assertEqual(len(books), 2)

    def test_borrow_available_book(self):
        self.assertTrue(borrow_book(1))
        self.assertFalse(borrow_book(1))
        self.assertTrue(return_book(1))

    def test_return_borrowed_book(self):
        self.assertTrue(return_book(3))
        self.assertFalse(return_book(3))
        self.assertTrue(borrow_book(3))

    def test_unknown_book(self):
        self.assertFalse(borrow_book(999))

    def test_search_books_by_title(self):
        result = search_books("Clean Code")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["title"], "Clean Code")

    def test_search_books_by_author(self):
        result = search_books("Scott Chacon")
        self.assertEqual(len(result), 1)

    def test_search_books_empty_keyword(self):
        self.assertEqual(search_books("   "), [])


if __name__ == "__main__":
    unittest.main()
