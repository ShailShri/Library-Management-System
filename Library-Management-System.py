import tkinter as tk
from tkinter import messagebox

# Library data
books = []

def add_book():
    title = entry_title.get()
    author = entry_author.get()
    if not title or not author:
        messagebox.showwarning("Input Error", "⚠️ Please enter both Title and Author.")
        return
    books.append({"title": title, "author": author, "available": True})
    messagebox.showinfo("Success", f"✅ Book '{title}' added.")
    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)

def search_book():
    keyword = entry_search.get().lower()
    if not keyword:
        messagebox.showwarning("Input Error", "⚠️ Enter Title or Author to search.")
        return
    found_books = [b for b in books if keyword in b["title"].lower() or keyword in b["author"].lower()]
    if not found_books:
        messagebox.showinfo("Search Result", "❌ No books found.")
    else:
        result = "\n".join([f"{b['title']} by {b['author']} - {'Available' if b['available'] else 'Issued'}" for b in found_books])
        messagebox.showinfo("Search Result", result)
    entry_search.delete(0, tk.END)

def issue_book():
    title = entry_issue.get().lower()
    for b in books:
        if b["title"].lower() == title:
            if b["available"]:
                b["available"] = False
                messagebox.showinfo("Issued", f"✅ Book '{b['title']}' issued successfully.")
            else:
                messagebox.showwarning("Unavailable", f"❌ Book '{b['title']}' is already issued.")
            entry_issue.delete(0, tk.END)
            return
    messagebox.showinfo("Not Found", f"❌ Book '{title}' not found.")
    entry_issue.delete(0, tk.END)

def return_book():
    title = entry_return.get().lower()
    for b in books:
        if b["title"].lower() == title:
            if not b["available"]:
                b["available"] = True
                messagebox.showinfo("Returned", f"✅ Book '{b['title']}' returned successfully.")
            else:
                messagebox.showwarning("Already Available", f"Book '{b['title']}' was not issued.")
            entry_return.delete(0, tk.END)
            return
    messagebox.showinfo("Not Found", f"❌ Book '{title}' not found.")
    entry_return.delete(0, tk.END)

def view_books():
    if not books:
        messagebox.showinfo("Library", "No books in the library.")
        return
    result = "\n".join([f"{b['title']} by {b['author']} - {'Available' if b['available'] else 'Issued'}" for b in books])
    messagebox.showinfo("Library Books", result)

# GUI
root = tk.Tk()
root.title("Library Management System")
root.geometry("450x500")

tk.Label(root, text="📚 Library Management System", font=("Arial", 16, "bold")).pack(pady=10)

# Add Book
tk.Label(root, text="Book Title:").pack()
entry_title = tk.Entry(root)
entry_title.pack()

tk.Label(root, text="Author:").pack()
entry_author = tk.Entry(root)
entry_author.pack()

tk.Button(root, text="Add Book", command=add_book).pack(pady=5)

# Search Book
tk.Label(root, text="Search by Title/Author:").pack()
entry_search = tk.Entry(root)
entry_search.pack()
tk.Button(root, text="Search Book", command=search_book).pack(pady=5)

# Issue Book
tk.Label(root, text="Issue Book (Enter Title):").pack()
entry_issue = tk.Entry(root)
entry_issue.pack()
tk.Button(root, text="Issue Book", command=issue_book).pack(pady=5)

# Return Book
tk.Label(root, text="Return Book (Enter Title):").pack()
entry_return = tk.Entry(root)
entry_return.pack()
tk.Button(root, text="Return Book", command=return_book).pack(pady=5)

# View All Books
tk.Button(root, text="View All Books", command=view_books).pack(pady=10)
tk.Button(root, text="Exit", command=root.quit).pack(pady=10)

root.mainloop()
