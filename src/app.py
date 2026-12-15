"""Kichik kutubxona boshqaruv moduli — GitFlow/CI-CD amaliyoti uchun."""
import argparse
import json

BOOKS_DB = [
    {"id": 1, "title": "Pro Git", "author": "Scott Chacon", "available": True},
    {"id": 2, "title": "Axborot tizimlari", "author": "J. Valacich", "available": True},
    {"id": 3, "title": "Clean Code", "author": "Robert C. Martin", "available": False},
]

def list_books(include_unavailable=True):
    """Kitoblar ro‘yxatini qaytaradi."""
    if include_unavailable:
        return [book.copy() for book in BOOKS_DB]
    return [book.copy() for book in BOOKS_DB if book["available"]]

def borrow_book(book_id):
    """Mavjud kitobni band qiladi; muvaffaqiyat bo‘lsa True qaytaradi."""
    for book in BOOKS_DB:
        if book["id"] == book_id and book["available"]:
            book["available"] = False
            return True
    return False

def return_book(book_id):
    """Band qilingan kitobni qaytaradi."""
    for book in BOOKS_DB:
        if book["id"] == book_id and not book["available"]:
            book["available"] = True
            return True
    return False
def search_books(keyword):
    """Kitoblarni nomi yoki muallifi bo‘yicha qidiradi."""
    keyword = keyword.strip().lower()

    if not keyword:
        return []

    return [
        book.copy()
        for book in BOOKS_DB
        if keyword in book["title"].lower()
        or keyword in book["author"].lower()
    ]
def main():
    parser = argparse.ArgumentParser(description="GitFlow amaliyoti uchun kutubxona moduli")
    parser.add_argument("--test", action="store_true", help="Ichki tekshiruvlarni bajarish")
    args = parser.parse_args()
    if args.test:
        # Asosiy testlar tests/test_app.py orqali ham bajariladi.
        assert len(list_books(include_unavailable=False)) == 2
        assert borrow_book(1) is True
        assert borrow_book(1) is False
        assert return_book(1) is True
        print("Ichki tekshiruvlar muvaffaqiyatli yakunlandi.")
    else:
        print(json.dumps(list_books(), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
