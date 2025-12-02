import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# --- Fayl yo‘li ---
DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "books.dat")

# --- Agar data papkasi mavjud bo‘lmasa, yaratish ---
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# --- Ma’lumotlarni yuklash va saqlash funksiyalari ---
def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_books(books):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=4, ensure_ascii=False)

# --- Asosiy oynani yaratish ---
root = tk.Tk()
root.title("📚 Smart Library — Shaxsiy Kitob Kolleksiyasi")
root.geometry("750x480")
root.resizable(False, False)

# --- Kitoblar ro‘yxati ---
books = load_books()

# --- Jadvalni yangilash ---
def refresh_table():
    for i in tree.get_children():
        tree.delete(i)
    for book in books:
        tree.insert("", "end", values=(book["title"], book["author"], book["genre"],
                                       book["year"], book["status"], book["rating"]))

# --- Kitob qo‘shish ---
def add_book():
    title = entry_title.get()
    author = entry_author.get()
    genre = entry_genre.get()
    year = entry_year.get()

    if not title or not author:
        messagebox.showwarning("Ogohlantirish", "Kitob nomi va muallif kiritilishi shart!")
        return

    books.append({
        "title": title,
        "author": author,
        "genre": genre,
        "year": year,
        "status": "o‘qilmagan",
        "rating": "-"
    })
    save_books(books)
    refresh_table()
    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)
    entry_genre.delete(0, tk.END)
    entry_year.delete(0, tk.END)
    messagebox.showinfo("Muvaffaqiyatli", "Kitob qo‘shildi!")

# --- Kitob o‘chirish ---
def delete_book():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Diqqat", "Avval kitobni tanlang!")
        return
    index = tree.index(selected[0])
    del books[index]
    save_books(books)
    refresh_table()
    messagebox.showinfo("O‘chirildi", "Tanlangan kitob o‘chirildi!")

# --- Holatini o‘zgartirish ---
def change_status():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Diqqat", "Avval kitobni tanlang!")
        return
    index = tree.index(selected[0])
    if books[index]["status"] == "o‘qilmagan":
        books[index]["status"] = "o‘qilgan"
    else:
        books[index]["status"] = "o‘qilmagan"
    save_books(books)
    refresh_table()

# --- Reyting berish ---
def rate_book():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Diqqat", "Avval kitobni tanlang!")
        return
    index = tree.index(selected[0])
    rating = rating_var.get()
    if rating == 0:
        messagebox.showwarning("Diqqat", "Avval reytingni tanlang!")
        return
    books[index]["rating"] = rating
    save_books(books)
    refresh_table()
    messagebox.showinfo("Reyting saqlandi", f"⭐ {books[index]['title']} uchun {rating} ball berildi.")

# --- UI elementlari ---
frame_input = tk.LabelFrame(root, text="Kitob ma'lumotlari", padx=10, pady=10)
frame_input.pack(fill="x", padx=10, pady=5)

tk.Label(frame_input, text="Kitob nomi:").grid(row=0, column=0, sticky="w")
entry_title = tk.Entry(frame_input, width=20)
entry_title.grid(row=0, column=1, padx=5)

tk.Label(frame_input, text="Muallif:").grid(row=0, column=2, sticky="w")
entry_author = tk.Entry(frame_input, width=20)
entry_author.grid(row=0, column=3, padx=5)

tk.Label(frame_input, text="Janr:").grid(row=1, column=0, sticky="w")
entry_genre = tk.Entry(frame_input, width=20)
entry_genre.grid(row=1, column=1, padx=5)

tk.Label(frame_input, text="Yil:").grid(row=1, column=2, sticky="w")
entry_year = tk.Entry(frame_input, width=20)
entry_year.grid(row=1, column=3, padx=5)

tk.Button(frame_input, text="➕ Qo‘shish", command=add_book, bg="#90EE90").grid(row=0, column=4, rowspan=2, padx=10, ipadx=10)

# --- Jadval (Treeview) ---
columns = ("title", "author", "genre", "year", "status", "rating")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)

for col in columns:
    tree.heading(col, text=col.capitalize())
    tree.column(col, width=110, anchor="center")

tree.pack(fill="both", expand=True, padx=10, pady=5)
refresh_table()

# --- Boshqaruv tugmalari ---
frame_controls = tk.Frame(root)
frame_controls.pack(pady=5)

tk.Button(frame_controls, text="📖 Holatini o‘zgartirish", command=change_status, bg="#FFD700").grid(row=0, column=0, padx=5)
tk.Button(frame_controls, text="⭐ Reyting berish", command=rate_book, bg="#87CEFA").grid(row=0, column=1, padx=5)
tk.Button(frame_controls, text="🗑️ O‘chirish", command=delete_book, bg="#FF7F7F").grid(row=0, column=2, padx=5)

rating_var = tk.IntVar()
tk.Label(frame_controls, text="Reyting:").grid(row=0, column=3, padx=(20, 0))
rating_menu = ttk.Combobox(frame_controls, textvariable=rating_var, values=[1, 2, 3, 4, 5], width=3)
rating_menu.grid(row=0, column=4)

# --- Dastur ishga tushiriladi ---
root.mainloop()
