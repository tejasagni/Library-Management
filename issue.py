from datetime import datetime
from data import library, issued_books
from show import show_books

def issue_book():
    show_books()
    try:
        book_id = int(input("\nEnter Book ID to issue: "))
        
        if book_id in library and library[book_id]["available"]:
            name = input("Enter student name: ")
            days = int(input("Enter number of days to issue: "))

            issue_date = datetime.now()

            issued_books[book_id] = {
                "student": name,
                "issue_date": issue_date,
                "days": days
            }

            library[book_id]["available"] = False

            print(f"\n✅ Book issued successfully to {name}")
            print(f"📅 Return within {days} days to avoid fine.")

        else:
            print("\n❌ Book not available!")

    except:
        print("\n⚠️ Invalid input!")