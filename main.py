import tkinter as tk
from tkinter import messagebox, ttk

CURRENCY = "£"


def add_transaction(description, amount, transactions, listbox, clear_form):
    description = description.get().strip()
    amount_text = amount.get().strip()

    if not description or not amount_text:
        messagebox.showerror("Missing data", "Enter a description and amount.")
        return

    try:
        value = float(amount_text)
    except ValueError:
        messagebox.showerror("Invalid amount", "Amount must be a number.")
        return

    transactions.append((description, value))
    listbox.insert(tk.END, f"{description}: {CURRENCY}{value:,.2f}")
    clear_form()


def clear_form(description, amount):
    description.delete(0, tk.END)
    amount.delete(0, tk.END)


def build_app():
    root = tk.Tk()
    root.title("Personal Finance — Functional")
    root.geometry("420x300")

    transactions = []
    frame = ttk.Frame(root, padding=16)
    frame.grid(sticky="nsew")

    ttk.Label(frame, text="Description").grid(row=0, column=0, sticky="w")
    description = ttk.Entry(frame, width=30)
    description.grid(row=1, column=0, columnspan=2, pady=(0, 10))

    ttk.Label(frame, text="Amount").grid(row=2, column=0, sticky="w")
    amount = ttk.Entry(frame, width=30)
    amount.grid(row=3, column=0, columnspan=2, pady=(0, 10))

    listbox = tk.Listbox(frame, height=7, width=42)
    listbox.grid(row=5, column=0, columnspan=2, pady=(15, 0))

    clear = lambda: clear_form(description, amount)
    ttk.Button(
        frame,
        text="Add transaction",
        command=lambda: add_transaction(
            description, amount, transactions, listbox, clear
        ),
    ).grid(row=4, column=0, sticky="w")
    ttk.Button(frame, text="Clear", command=clear).grid(row=4, column=1, sticky="e")

    root.mainloop()


if __name__ == "__main__":
    build_app()
