import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from turtle import title

# Create the main window
window = tk.Tk()
window.withdraw()

window.title("Library Management System")
window.geometry("900x600")
window.configure(bg="lightblue")

# Create database
connection = sqlite3.connect("library.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id TEXT,
    title TEXT,
    author TEXT,
    quantity INTEGER
)
""")
connection.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS borrowed_books (
    book_id TEXT,
    title TEXT,
    student_id TEXT,
    student_name TEXT,
    phone_number TEXT
)
""")

connection.commit()

def login():
 username = username_entry.get()
 password = password_entry.get()

 if username == "admin" and password == "admin123":

    messagebox.showinfo(
        "Welcome",
        "Welcome, Admin!\nLogin Successful!"
    )

    login_window.withdraw()
    window.deiconify()
 else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password!"
        )

def logout():
    window.withdraw()
    login_window.deiconify()

def open_add_book():
    add_window = tk.Toplevel(window)
    add_window.title("Add Book")
    add_window.geometry("400x300")

    tk.Label(add_window, text="Book ID").pack()
    book_id_entry = tk.Entry(add_window)
    book_id_entry.pack()

    tk.Label(add_window, text="Book Title").pack()
    title_entry = tk.Entry(add_window)
    title_entry.pack()

    tk.Label(add_window, text="Author").pack()
    author_entry = tk.Entry(add_window)
    author_entry.pack()

    tk.Label(add_window, text="Quantity").pack()
    quantity_entry = tk.Entry(add_window)
    quantity_entry.pack()

    def save_book():
        book_id = book_id_entry.get()
        title = title_entry.get()
        author = author_entry.get()
        quantity = quantity_entry.get()

        cursor.execute(
            "INSERT INTO books VALUES (?, ?, ?, ?)",
            (book_id, title, author, quantity)
        )
        connection.commit()

        messagebox.showinfo("Success", "Book Saved Successfully!")

    tk.Button(add_window, text="Save", command=save_book).pack(pady=10)

def view_books():
    view_window = tk.Toplevel(window)
    view_window.title("View Books")
    view_window.geometry("600x300")

    tree = ttk.Treeview(
        view_window,
        columns=("Book ID", "Title", "Author", "Quantity"),
        show="headings"
    )

    tree.heading("Book ID", text="Book ID")
    tree.heading("Title", text="Title")
    tree.heading("Author", text="Author")
    tree.heading("Quantity", text="Quantity")

    tree.column("Book ID", width=100)
    tree.column("Title", width=200)
    tree.column("Author", width=150)
    tree.column("Quantity", width=80)

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    for book in books:
        tree.insert("", tk.END, values=book)

    scrollbar = ttk.Scrollbar(view_window, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    tree.pack(fill="both", expand=True)

def search_book():
    search_window = tk.Toplevel(window)
    search_window.title("Search Book")
    search_window.geometry("400x250")

    tk.Label(search_window, text="Enter Book ID").pack()

    search_entry = tk.Entry(search_window)
    search_entry.pack()

    result_label = tk.Label(search_window, text="")
    result_label.pack(pady=10)

    def find_book():
        book_id = search_entry.get()

        cursor.execute(
            "SELECT * FROM books WHERE book_id=?",
            (book_id,)
        )

        book = cursor.fetchone()

        if book:
            result_label.config(text=str(book))
        else:
            result_label.config(text="Book not found!")

    tk.Button(
        search_window,
        text="Search",
        command=find_book
    ).pack(pady=10)

def delete_book():
    delete_window = tk.Toplevel(window)
    delete_window.title("Delete Book")
    delete_window.geometry("400x250")

    tk.Label(delete_window, text="Enter Book ID").pack()

    delete_entry = tk.Entry(delete_window)
    delete_entry.pack()

    def remove_book():
        book_id = delete_entry.get()

        cursor.execute(
            "DELETE FROM books WHERE book_id=?",
            (book_id,)
        )
        connection.commit()

        messagebox.showinfo("Success", "Book Deleted Successfully!")

    tk.Button(
        delete_window,
        text="Delete",
        command=remove_book
    ).pack(pady=10)

def borrow_book():
    borrow_window = tk.Toplevel(window)
    borrow_window.title("Borrow Book")
    borrow_window.geometry("400x350")

    tk.Label(borrow_window, text="Enter Book ID").pack()
    borrow_entry = tk.Entry(borrow_window)
    borrow_entry.pack()

    tk.Label(borrow_window, text="Student ID").pack()
    student_id_entry = tk.Entry(borrow_window)
    student_id_entry.pack()

    tk.Label(borrow_window, text="Student Name").pack()
    student_name_entry = tk.Entry(borrow_window)
    student_name_entry.pack()

    tk.Label(borrow_window, text="Phone Number").pack()
    phone_entry = tk.Entry(borrow_window)
    phone_entry.pack()

    def borrow():
        book_id = borrow_entry.get()
        student_id = student_id_entry.get()
        student_name = student_name_entry.get()
        phone_number = phone_entry.get()

        cursor.execute(
            "SELECT title, quantity FROM books WHERE book_id=?",
            (book_id,)
        )

        book = cursor.fetchone()

        if book:
            title = book[0]
            quantity = book[1]

            if quantity > 0:

                cursor.execute(
                    "INSERT INTO borrowed_books VALUES (?, ?, ?, ?, ?)",
                    (
                        book_id,
                        title,
                        student_id,
                        student_name,
                        phone_number
                    )
                )

                cursor.execute(
                    "UPDATE books SET quantity=? WHERE book_id=?",
                    (quantity - 1, book_id)
                )

                connection.commit()

                messagebox.showinfo(
                    "Success",
                    "Book Borrowed Successfully!"
                )

            else:
                messagebox.showinfo(
                    "Unavailable",
                    "This book is out of stock!"
                )

        else:
            messagebox.showinfo(
                "Error",
                "Book not found!"
            )

    tk.Button(
        borrow_window,
        text="Borrow",
        command=borrow
    ).pack(pady=10)

def return_book():
    return_window = tk.Toplevel(window)
    return_window.title("Return Book")
    return_window.geometry("400x250")

    tk.Label(return_window, text="Enter Book ID").pack()

    return_entry = tk.Entry(return_window)
    return_entry.pack()

    tk.Label(return_window, text="Student ID").pack()
    student_id_entry = tk.Entry(return_window)
    student_id_entry.pack()

    tk.Label(return_window, text="Student Name").pack()
    student_name_entry = tk.Entry(return_window)
    student_name_entry.pack()

    tk.Label(return_window, text="Phone Number").pack()
    phone_entry = tk.Entry(return_window)
    phone_entry.pack()
    
    def return_borrowed_book():
        book_id = return_entry.get()
        student_id = student_id_entry.get()
        student_name = student_name_entry.get()
        phone_number = phone_entry.get()
        
        cursor.execute(
            "SELECT quantity FROM books WHERE book_id=?",
            (book_id,)
        )

        book = cursor.fetchone()

        cursor.execute(
    """
    SELECT * FROM borrowed_books
    WHERE book_id=? AND student_id=? AND student_name=? AND phone_number=?
    """,
    (
        book_id,
        student_id,
        student_name,
        phone_number
    )
)

        borrow_record = cursor.fetchone()

        if book and borrow_record:
            quantity = book[0]

            cursor.execute(
                "UPDATE books SET quantity=? WHERE book_id=?",
                (quantity + 1, book_id)
            )

            cursor.execute(
                "DELETE FROM borrowed_books WHERE book_id=?",
                (book_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Book Returned Successfully!"
            )

        else:
            messagebox.showinfo(
                "Error",
                "Book not found!"
            )

    tk.Button(
        return_window,
        text="Return",
        command=return_borrowed_book
    ).pack(pady=10)

def view_borrowed_books():
    borrowed_window = tk.Toplevel(window)
    borrowed_window.title("Borrowed Books")
    borrowed_window.geometry("700x400")

    borrowed_list = tk.Text(
        borrowed_window,
        width=80,
        height=20
    )
    borrowed_list.pack()

    cursor.execute("SELECT * FROM borrowed_books")

    records = cursor.fetchall()

    borrowed_list.insert(
    tk.END,
    f"{'Book ID':<10}{'Title':<25}{'Student ID':<15}{'Student Name':<20}{'Phone Number':<15}\n"
)
    borrowed_list.insert(
        tk.END,
        "-" * 80 + "\n"
    )

    for record in records:
        borrowed_list.insert(
    tk.END,
    f"{record[0]:<10}{record[1]:<25}{record[2]:<15}{record[3]:<20}{record[4]:<15}\n"
)

def update_book():
    update_window = tk.Toplevel(window)
    update_window.title("Update Book")
    update_window.geometry("400x400")

    tk.Label(update_window, text="Book ID").pack()
    book_id_entry = tk.Entry(update_window)
    book_id_entry.pack()

    tk.Label(update_window, text="New Title").pack()
    title_entry = tk.Entry(update_window)
    title_entry.pack()

    tk.Label(update_window, text="New Author").pack()
    author_entry = tk.Entry(update_window)
    author_entry.pack()

    tk.Label(update_window, text="New Quantity").pack()
    quantity_entry = tk.Entry(update_window)
    quantity_entry.pack()

    def save_update():
        cursor.execute(
            """
            UPDATE books
            SET title=?, author=?, quantity=?
            WHERE book_id=?
            """,
            (
                title_entry.get(),
                author_entry.get(),
                quantity_entry.get(),
                book_id_entry.get()
            )
        )

        connection.commit()
        messagebox.showinfo("Success", "Book Updated Successfully!")

    tk.Button(
        update_window,
        text="Update",
        command=save_update
    ).pack(pady=10)

# Heading
heading = tk.Label(
    window,
    text="📚 Library Management System 📚",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="darkblue"
)
heading.pack(pady=30)
button_frame = tk.Frame(
    window,
    bg="white",
    padx=35,
    pady=25
)
button_frame.pack(pady=20)

# Buttons
add_button = tk.Button(
    button_frame,
    text="Add Book",
    width=20,
    height=2,
    command=open_add_book,
    bg="green",
    fg="white",
    font=("Arial", 11, "bold")
)
add_button.pack(pady=5)

view_button = tk.Button(
    button_frame,
    text="View Books",
    width=20,
    height=2,
    command=view_books,
    bg="dodgerblue",
    fg="white",
    font=("Arial", 11, "bold")
)

view_button.pack(pady=5)

search_button = tk.Button(
    button_frame,
    text="Search Book",
    width=20,
    height=2,
    command=search_book,
    bg="orange",
    fg="white",
    font=("Arial", 11, "bold")
)
search_button.pack(pady=5)

delete_button = tk.Button(
    button_frame,
    text="Delete Book",
    width=20,
    command=delete_book,
    bg="red",
    fg="white",
    font=("Arial", 11, "bold")
)
delete_button.pack(pady=5)

borrow_button = tk.Button(
    button_frame,
    text="Borrow Book",
    width=20,
    height=2,
    command=borrow_book,
    bg="purple",
    fg="white",
    font=("Arial", 11, "bold")
)
borrow_button.pack(pady=5)

return_button = tk.Button(
    button_frame,
    text="Return Book",
    width=20,
    height=2,
    command=return_book,
    bg="darkgreen",
    fg="white",
    font=("Arial", 11, "bold")
)
return_button.pack(pady=5)

update_button = tk.Button(
    button_frame,
    text="Update Book",
    width=20,
    height=2,
    command=update_book,
    bg="chocolate",
    fg="white",
    font=("Arial", 11, "bold")

)
update_button.pack(pady=5)

borrowed_button = tk.Button(
    button_frame,
    text="View Borrowed Books",
    width=20,
    height=2,
    command=view_borrowed_books,
    bg="navy",
    fg="white",
    font=("Arial", 11, "bold")
)
borrowed_button.pack(pady=5)

logout_button = tk.Button(
    button_frame,
    text="Logout",
    width=20,
    height=2,
    command=logout,
    bg="black",
    fg="white",
    font=("Arial", 11, "bold")
)
logout_button.pack(pady=5)

login_window = tk.Toplevel()

login_window.title("Login System")
login_window.geometry("350x220")
login_window.configure(bg="white")

tk.Label(login_window,
         text="Library Management System Login",
         font=("Arial", 14, "bold"),
         bg="white").pack(pady=10)

tk.Label(login_window, text="Username", bg="white").pack()
username_entry = tk.Entry(login_window)
username_entry.pack()

tk.Label(login_window, text="Password", bg="white").pack()
password_entry = tk.Entry(login_window, show="*")
password_entry.pack()

tk.Button(
    login_window,
    text="Login",
    command=login,
    bg="green",
    fg="white"
).pack(pady=15)

window.mainloop()
