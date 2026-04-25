from data import library

def show_books():
    print("\n📚 Available Books:")
    for book_id, book in library.items():
        status = "Available" if book["available"] else "Issued"
        print(f"{book_id}. {book['title']} - {status}")