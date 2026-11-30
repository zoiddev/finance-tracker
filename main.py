import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

CURRENCY = "£"


def add_transaction(
    trans_date,
    description,
    current_balance,
    amount,
    category,
    transactions,
    tree,
    clear_form,
):
    description = description.get().strip()
    amount_text = amount.get().strip()
    date_text = trans_date.get().strip()

    if not description or not amount_text:
        messagebox.showerror("Missing data", "Enter a description and amount.")
        return

    try:
        value = float(amount_text)
    except ValueError:
        messagebox.showerror("Invalid amount", "Amount must be a number.")
        return

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror(
            "Invalid date",
            "Use the format YYYY-MM-DD.",
        )
        return

    kind = category.get()
    sign = "-" if kind == "Expense" else "+"
    global next_id

    transaction_id = next_id
    transactions.append((transaction_id, date_text, description, value, kind))

    update_balance(transactions, current_balance)

    #    listbox.insert(tk.END, f"{date_text} {description}: {sign}{CURRENCY}{value:,.2f}")
    tree.insert(
        "",
        tk.END,
        iid=str(transaction_id),
        values=(date_text, description, kind, f"{sign}{CURRENCY}{value:,.2f}"),
    )
    next_id += 1
    clear_form()


def clear_form(trans_date, description, amount):
    description.delete(0, tk.END)
    amount.delete(0, tk.END)

    t_date = datetime.now().astimezone().date()
    trans_date.delete(0, tk.END)
    trans_date.insert(0, str(t_date))


def update_balance(transactions, current_balance):
    balance = calculate_balance(transactions)
    current_balance.set(f"Balance: {balance:,.2f}")


def delete_selected_transaction(tree, transactions, current_balance):
    selected = tree.selection()

    if not selected:
        return

    transaction_id = int(selected[0])

    transactions[:] = [
        transaction for transaction in transactions if transaction[0] != transaction_id
    ]

    tree.delete(selected[0])
    update_balance(transactions, current_balance)


def calculate_balance(transactions):
    balance = 0

    for _, _, _, amount, kind in transactions:
        if kind == "Income":
            balance += amount
        else:
            balance -= amount

    return balance


def build_app():
    root = tk.Tk()
    root.title("Personal Finance — Functional")
    root.geometry("830x300")
    global next_id
    next_id = 1

    transactions = []
    frame = ttk.Frame(root, padding=16)
    frame.grid(sticky="nsew")

    ttk.Label(frame, text="Description").grid(row=0, column=0, sticky="w")
    description = ttk.Entry(frame, width=30)
    description.grid(row=1, column=0, columnspan=2, pady=0, padx=2, sticky="w")

    current_balance = tk.StringVar()
    current_balance.set("Balance: 0.00")
    ttk.Label(frame, textvariable=current_balance).grid(
        row=0, column=0, padx=300, sticky="w"
    )

    ttk.Label(frame, text="Date").grid(row=2, column=0, sticky="w")
    trans_date = ttk.Entry(frame, width=12)
    t_date = datetime.now().astimezone().date()

    trans_date.insert(0, str(t_date))
    trans_date.grid(row=3, column=0, pady=(0, 10), sticky="w")

    ttk.Label(frame, text="Amount").grid(row=2, column=0, padx=90, sticky="w")
    amount = ttk.Entry(frame, width=12)
    amount.grid(row=3, column=0, padx=90, pady=2, sticky="w")

    ttk.Label(frame, text="Category").grid(
        row=2, column=0, padx=180, pady=2, sticky="w"
    )
    category = ttk.Combobox(
        frame, state="readonly", values=("Income", "Expense"), width=12
    )
    category.set("Expense")
    category.grid(row=3, column=0, padx=180, pady=(0, 10), sticky="w")

    # listbox = tk.Listbox(frame, height=7, width=42)
    # listbox.grid(row=5, column=0, columnspan=2, pady=(15, 0))
    tree = ttk.Treeview(
        frame,
        columns=("date", "description", "kind", "amount"),
        show="headings",
    )
    for column in ("date", "description", "kind", "amount"):
        tree.heading(column, text=column.title())

    tree.grid(row=5, column=0, columnspan=1, pady=(15, 0))

    clear = lambda: clear_form(trans_date, description, amount)
    delete = lambda: delete_selected_transaction(tree, transactions, current_balance)

    ttk.Button(
        frame,
        text="Add transaction",
        command=lambda: add_transaction(
            trans_date,
            description,
            current_balance,
            amount,
            category,
            transactions,
            tree,
            clear,
        ),
    ).grid(row=4, column=0, sticky="w")

    ttk.Button(frame, text="Delete selected transaction", command=delete).grid(
        row=4, column=0, padx=120, sticky="w"
    )
    ttk.Button(frame, text="Clear", command=clear).grid(
        row=4, column=0, padx=300, sticky="w"
    )

    root.mainloop()


if __name__ == "__main__":
    build_app()
