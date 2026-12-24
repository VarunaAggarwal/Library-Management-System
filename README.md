
# Library Management System

A Python-based Library Management System built using SQLite3. It helps manage books, library members, and book issue and return transactions.

## Features

- Add new books to the library.
- Register library members.
- Search for books by title.
- Issue books to registered members.
- Return previously issued books.
- Track available book quantities.

## Database Design

The application uses SQLite with three tables:

### 1. books

Stores information about books.

| Column | Description |
|---|---|
| book_id | Primary key; unique book ID |
| title | Book title |
| author | Author's name |
| quantity | Available quantity |

### 2. members

Stores registered library members.

| Column | Description |
|---|---|
| member_id | Primary key; unique member ID |
| name | Member's name |
| email | Member's email address (unique) |

### 3. issued_books

Stores book issue and return transactions.

| Column | Description |
|---|---|
| issue_id | Primary key; unique transaction ID |
| book_id | References the books table |
| member_id | References the members table |
| issue_date | Date the book was issued |
| return_date | Date the book was returned |
| status | Current transaction status |

The `issued_books` table connects books and members through their IDs.

## Technologies Used

- Python 3
- SQLite3
- SQL

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in Terminal.
4. Run the following command:

```bash
python3 library_system.py
```
The repository includes library.db with the existing project records. If you delete this database file, the application will recreate the database and required tables when run again.

## Project Files

- `library_system.py` – Main Python application.
- `library.db` – SQLite database containing the library tables and existing records.
- `README.md` – Project documentation and setup instructions.

## Author

Varuna Aggarwal
