
import sqlite3

# Connect to the library database
connection = sqlite3.connect("library.db")
cursor = connection.cursor()

# Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    quantity INTEGER NOT NULL
)
""")

# Create members table
cursor.execute("""
CREATE TABLE IF NOT EXISTS members (
    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")
# Create book issue table
cursor.execute("""
CREATE TABLE IF NOT EXISTS issued_books (
    issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER,
    member_id INTEGER,
    issue_date TEXT,
    return_date TEXT,
    status TEXT DEFAULT 'Issued',
    FOREIGN KEY (book_id) REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
)
""")

connection.commit()

print("Library Management System")
# Add a new book
def add_book():
    print("\n--- Add New Book ---")

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    quantity = int(input("Enter quantity: "))

    cursor.execute("""
    INSERT INTO books (title, author, quantity)
    VALUES (?, ?, ?)
    """, (title, author, quantity))

    connection.commit()
    print("Book added successfully!")
    # Register a new library member
def register_member():
    print("\n--- Register New Member ---")

    name = input("Enter member name: ")
    email = input("Enter member email: ")

    try:
        cursor.execute("""
        INSERT INTO members (name, email)
        VALUES (?, ?)
        """, (name, email))

        connection.commit()
        print("Member registered successfully!")

    except sqlite3.IntegrityError:
        print("Error: This email is already registered!")

# Search for a book
def search_book():
    print("\n--- Search for Book ---")

    title = input("Enter book title to search: ")

    cursor.execute("""
    SELECT * FROM books
    WHERE title LIKE ?
    """, ('%' + title + '%',))

    books = cursor.fetchall()

    if books:
        for book in books:
            print("\nBook ID:", book[0])
            print("Title:", book[1])
            print("Author:", book[2])
            print("Available Quantity:", book[3])
    else:
        print("No matching books found!")


# Issue a book to a member
def issue_book():
    print("\n--- Issue a Book ---")

    book_id = int(input("Enter book ID: "))
    member_id = int(input("Enter member ID: "))
    issue_date = input("Enter issue date (YYYY-MM-DD): ")

    cursor.execute(
        "SELECT quantity FROM books WHERE book_id = ?",
        (book_id,)
    )
    book = cursor.fetchone()

    cursor.execute(
        "SELECT * FROM members WHERE member_id = ?",
        (member_id,)
    )
    member = cursor.fetchone()

    if book is None:
        print("Book not found!")
    elif member is None:
        print("Member not found!")
    elif book[0] <= 0:
        print("This book is currently unavailable!")
    else:
        cursor.execute("""
        INSERT INTO issued_books (book_id, member_id, issue_date)
        VALUES (?, ?, ?)
        """, (book_id, member_id, issue_date))

        cursor.execute("""
        UPDATE books
        SET quantity = quantity - 1
        WHERE book_id = ?
        """, (book_id,))

        connection.commit()
        print("Book issued successfully!")

# Return a book
def return_book():
    print("\n--- Return a Book ---")

    issue_id = int(input("Enter issue ID: "))
    return_date = input("Enter return date (YYYY-MM-DD): ")

    cursor.execute("""
    SELECT book_id FROM issued_books
    WHERE issue_id = ? AND status = 'Issued'
    """, (issue_id,))

    record = cursor.fetchone()

    if record is None:
        print("No active issue record found!")
    else:
        book_id = record[0]

        cursor.execute("""
        UPDATE issued_books
        SET status = 'Returned', return_date = ?
        WHERE issue_id = ?
        """, (return_date, issue_id))

        cursor.execute("""
        UPDATE books
        SET quantity = quantity + 1
        WHERE book_id = ?
        """, (book_id,))

        connection.commit()
        print("Book returned successfully!")


# Main menu
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add New Book")
    print("2. Register New Member")
    print("3. Search for Book")
    print("4. Issue a Book")
    print("5. Return a Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        register_member()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Thank you for using the Library Management System!")
        break
    else:
        print("Invalid choice! Please try again.")

connection.close()

