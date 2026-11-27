import tkinter as tk
from datetime import date, datetime, timezone
from tkinter import messagebox, ttk

CURRENCY = "£"


def add_transaction(
    date_fmt,
    description,
    current_balance,
    amount,
    category,
    transactions,
    listbox,
    clear_form,
):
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

    kind = category.get()
    sign = "-" if kind == "Expense" else "+"

    transactions.append((date_fmt, description, value, kind))
    balance = calculate_balance(transactions)

    current_balance.set(f"Balance: {balance:,.2f}")

    listbox.insert(tk.END, f"{date_fmt} {description}: {sign}{CURRENCY}{value:,.2f}")
    clear_form()


def clear_form(trans_date, description, amount):
    description.delete(0, tk.END)
    amount.delete(0, tk.END)
    trans_date.text = datetime.now()


def calculate_balance(transactions):
    balance = 0

    for _, _, amount, kind in transactions:
        if kind == "Income":
            balance += amount
        else:
            balance -= amount

    return balance


def build_app():
    root = tk.Tk()
    root.title("Personal Finance — Functional")
    root.geometry("420x300")

    transactions = []
    frame = ttk.Frame(root, padding=16)
    frame.grid(sticky="nsew")

    ttk.Label(frame, text="Description").grid(row=0, column=0, sticky="w")
    description = ttk.Entry(frame, width=30)
    description.grid(row=1, column=0, columnspan=2, pady=(0, 10), sticky="w")

    current_balance = tk.StringVar()
    current_balance.set("Balance: 0.00")
    ttk.Label(frame, textvariable=current_balance).grid(row=0, column=1, sticky="e")

    ttk.Label(frame, text="Date").grid(row=2, column=0, sticky="w")
    trans_date = ttk.Entry(frame, width=30)
    t_date = datetime.now()
    date_fmt = t_date.strftime("%Y-%m-%d")
    trans_date.insert(0, date_fmt)
    trans_date.grid(row=3, column=0, columnspan=1, pady=(0, 10), sticky="w")

    ttk.Label(frame, text="Amount").grid(row=2, column=1, sticky="w")
    amount = ttk.Entry(frame, width=30)
    amount.grid(row=3, column=1, columnspan=2, pady=(0, 10), sticky="w")

    ttk.Label(frame, text="Category").grid(row=2, column=2, sticky="e")
    category = ttk.Combobox(
        frame, state="readonly", values=("Income", "Expense"), width=27
    )
    category.set("Expense")
    category.grid(row=3, column=2, columnspan=2, padx=(10, 0), pady=(0, 10))

    listbox = tk.Listbox(frame, height=7, width=42)
    listbox.grid(row=5, column=0, columnspan=2, pady=(15, 0))

    clear = lambda: clear_form(trans_date, description, amount)
    ttk.Button(
        frame,
        text="Add transaction",
        command=lambda: add_transaction(
            trans_date.get(),
            description,
            current_balance,
            amount,
            category,
            transactions,
            listbox,
            clear,
        ),
    ).grid(row=4, column=0, sticky="w")
    ttk.Button(frame, text="Clear", command=clear).grid(row=4, column=1, sticky="e")

    root.mainloop()


if __name__ == "__main__":
    build_app()
