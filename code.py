import tkinter as tk
from tkinter import messagebox
import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2800,
    "AMZN": 3300,
    "MSFT": 300
}

portfolio = {}

def add_stock():
    stock = stock_entry.get().upper().strip()
    qty = qty_entry.get().strip()

    if stock not in stock_prices:
        messagebox.showerror("Error", "Invalid stock name")
        return

    if not qty.isdigit() or int(qty) <= 0:
        messagebox.showerror("Error", "Enter valid quantity")
        return

    qty = int(qty)

    if stock in portfolio:
        portfolio[stock] += qty
    else:
        portfolio[stock] = qty

    update_display()
    stock_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)

def update_display():
    output.delete("1.0", tk.END)
    total = 0

    output.insert(tk.END, "Your Portfolio:\n\n")

    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total += value
        output.insert(tk.END, f"{stock}  {qty} x ${price} = ${value}\n")

    output.insert(tk.END, "\n----------------------\n")
    output.insert(tk.END, f"Total: ${total}")

def save_txt():
    if not portfolio:
        return
    with open("portfolio.txt", "w") as f:
        total = 0
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            total += value
            f.write(f"{stock} {qty} x {price} = {value}\n")
        f.write(f"\nTotal: {total}")
    messagebox.showinfo("Saved", "Saved as portfolio.txt")

def save_csv():
    if not portfolio:
        return
    with open("portfolio.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        total = 0
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            total += value
            writer.writerow([stock, qty, price, value])
        writer.writerow([])
        writer.writerow(["Total", "", "", total])
    messagebox.showinfo("Saved", "Saved as portfolio.csv")

window = tk.Tk()
window.title("Stock Portfolio Tracker")
window.geometry("500x500")

title = tk.Label(window, text="Stock Portfolio Tracker", font=("Arial", 16))
title.pack(pady=10)

frame = tk.Frame(window)
frame.pack(pady=10)

tk.Label(frame, text="Stock:").grid(row=0, column=0)
stock_entry = tk.Entry(frame)
stock_entry.grid(row=0, column=1)

tk.Label(frame, text="Quantity:").grid(row=1, column=0)
qty_entry = tk.Entry(frame)
qty_entry.grid(row=1, column=1)

add_btn = tk.Button(window, text="Add Stock", command=add_stock)
add_btn.pack(pady=5)

output = tk.Text(window, height=15, width=50)
output.pack(pady=10)

btn_frame = tk.Frame(window)
btn_frame.pack()

save_txt_btn = tk.Button(btn_frame, text="Save TXT", command=save_txt)
save_txt_btn.grid(row=0, column=0, padx=10)

save_csv_btn = tk.Button(btn_frame, text="Save CSV", command=save_csv)
save_csv_btn.grid(row=0, column=1, padx=10)

exit_btn = tk.Button(window, text="Exit", command=window.quit)
exit_btn.pack(pady=10)

window.mainloop()