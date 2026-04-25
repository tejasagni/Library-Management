from show import show_books
from issue import issue_book
from return_book import return_book
from add_books import add_book

def main():
    while True:
        print("1. Show Books")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Add Book")
        print("5. Exit")
       
        choice = input("Enter your choice: ")
        if choice == "1":
            show_books()
        elif choice == "2":
            issue_book()
        elif choice == "3":
            return_book()
        elif choice == "4":
            add_book()
        elif choice == "5":
            print("\n👋 Exiting... Thank you!")
            break
        else:
            print("\n⚠️ Invalid choice, try again!")



main()