
# Library Book Management System

books = {
    "101": {"name": "Python Basics", "status": "Available"},
    "102": {"name": "Learn SQL", "status": "Available"},
    "103": {"name": "Linux Basics", "status": "Available"}
}

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Remove Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # Add Book
    if choice == "1":
        book_id = input("Enter Book ID: ")

        if book_id in books:
            print("Book ID already exists!")
        else:
            name = input("Enter Book Name: ")
            books[book_id] = {
                "name": name,
                "status": "Available"
            }
            print("Book added successfully!")

    # Display Books
    elif choice == "2":
        print("\n--- All Books ---")

        if not books:
            print("No books available.")

        for book_id, book in books.items():
            print(f"{book_id} | {book['name']} | {book['status']}")

    # Search Book
    elif choice == "3":
        book_id = input("Enter Book ID: ")

        if book_id in books:
            print("Book Name:", books[book_id]["name"])
            print("Status:", books[book_id]["status"])
        else:
            print("Book not found!")

    # Issue Book
    elif choice == "4":
        book_id = input("Enter Book ID: ")

        if book_id not in books:
            print("Book not found!")
        elif books[book_id]["status"] == "Issued":
            print("Book already issued!")
        else:
            books[book_id]["status"] = "Issued"
            print("Book issued successfully!")

    # Return Book
    elif choice == "5":
        book_id = input("Enter Book ID: ")

        if book_id not in books:
            print("Book not found!")
        elif books[book_id]["status"] == "Available":
            print("Book is already available!")
        else:
            books[book_id]["status"] = "Available"
            print("Book returned successfully!")

    # Remove Book
    elif choice == "6":
        book_id = input("Enter Book ID: ")

        if book_id not in books:
            print("Book not found!")
        elif books[book_id]["status"] == "Issued":
            print("Return the book before removing it!")
        else:
            del books[book_id]
            print("Book removed successfully!")

    # Exit
    elif choice == "7":
        print("Thank you for using the library!")
        break

    else:
        print("Invalid choice! Try again.")
