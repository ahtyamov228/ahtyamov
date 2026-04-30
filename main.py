import tkinter as tk
from tkinter import messagebox, ttk
import json
import random

DATA_FILE = "history.json"

QUOTES = [
    {"text": "To be or not to be", "author": "Shakespeare", "theme": "philosophy"},
    {"text": "Stay hungry, stay foolish", "author": "Steve Jobs", "theme": "motivation"},
    {"text": "I think, therefore I am", "author": "Descartes", "theme": "philosophy"},
    {"text": "Just do it", "author": "Nike", "theme": "motivation"}
]


class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")

        self.history = []

        tk.Button(root, text="Сгенерировать цитату", command=self.generate_quote).grid(row=0, columnspan=2)

        self.quote_label = tk.Label(root, text="", wraplength=300)
        self.quote_label.grid(row=1, columnspan=2)

        self.tree = ttk.Treeview(root, columns=("Text", "Author", "Theme"), show="headings")
        for col in ("Text", "Author", "Theme"):
            self.tree.heading(col, text=col)
        self.tree.grid(row=2, columnspan=2)

        tk.Label(root, text="Фильтр автор").grid(row=3, column=0)
        self.filter_author = tk.Entry(root)
        self.filter_author.grid(row=3, column=1)

        tk.Label(root, text="Фильтр тема").grid(row=4, column=0)
        self.filter_theme = tk.Entry(root)
        self.filter_theme.grid(row=4, column=1)

        tk.Button(root, text="Фильтровать", command=self.filter_quotes).grid(row=5, columnspan=2)

        self.load_data()

    def generate_quote(self):
        quote = random.choice(QUOTES)
        self.quote_label.config(text=f"{quote['text']} - {quote['author']}")

        self.history.append(quote)
        self.update_table(self.history)
        self.save_data()

    def update_table(self, data):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for q in data:
            self.tree.insert("", tk.END, values=(q["text"], q["author"], q["theme"]))

    def filter_quotes(self):
        author = self.filter_author.get()
        theme = self.filter_theme.get()

        filtered = self.history

        if author:
            filtered = [q for q in filtered if q["author"] == author]

        if theme:
            filtered = [q for q in filtered if q["theme"] == theme]

        self.update_table(filtered)

    def save_data(self):
        with open(DATA_FILE, "w") as f:
            json.dump(self.history, f, indent=4)

    def load_data(self):
        try:
            with open(DATA_FILE, "r") as f:
                self.history = json.load(f)
                self.update_table(self.history)
        except:
            self.history = []


if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteApp(root)
    root.mainloop()
