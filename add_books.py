from data import library

def add_book():
    try:
        title = input("\nEnter book title: ").strip()

        if not title:
            print("\n⚠️ Book title cannot be empty!")
            return

        # Generate new unique Book ID
        if library:
            new_id = max(library.keys()) + 1
        else:
            new_id = 1

        library[new_id] = {
            "title": title,
            "available": True
        }

        print(f"\n✅ Book '{title}' added successfully with ID {new_id}")

    except:
        print("\n⚠️ Error adding book!")