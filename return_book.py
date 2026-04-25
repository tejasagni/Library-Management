from datetime import datetime
from data import library, issued_books
from fine import calculate_fine

def return_book():
    try:
        book_id = int(input("\nEnter Book ID to return: "))

        if book_id in issued_books:
            record = issued_books[book_id]

            return_date = datetime.now()
            issue_date = record["issue_date"]
            allowed_days = record["days"]

            total_days = (return_date - issue_date).days
            late_days = total_days - allowed_days

            if late_days > 0:
                fine = calculate_fine(late_days)
                print(f"\n⚠️ Late by {late_days} days")
                print(f"💰 Fine to pay: Rs {fine}")
            else:
                print("\n✅ Book returned on time. No fine!")

            library[book_id]["available"] = True
            del issued_books[book_id]

        else:
            print("\n❌ Invalid Book ID!")

    except:
        print("\n⚠️ Invalid input!")