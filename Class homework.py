import tkinter as tk
from tkinter import ttk

# Main window
root = tk.Tk()
root.title("Food Order Form")

# Email
tk.Label(root, text="Email").grid(row=0, column=0, sticky="w", padx=5, pady=5)
email_entry = tk.Entry(root, width=30)
email_entry.grid(row=0, column=1, padx=5, pady=5)

# Password
tk.Label(root, text="Password").grid(row=1, column=0, sticky="w", padx=5, pady=5)
password_entry = tk.Entry(root, width=30, show="*")
password_entry.grid(row=1, column=1, padx=5, pady=5)

# Food choice
tk.Label(root, text="What food would you like:").grid(row=2, column=0, columnspan=2, sticky="w", padx=5, pady=5)
food_dropdown = ttk.Combobox(root)
food_dropdown.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

# Beverage choice
tk.Label(root, text="What beverage would you like:").grid(row=4, column=0, columnspan=2, sticky="w", padx=5, pady=5)
beverage_dropdown = ttk.Combobox(root)
beverage_dropdown.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

# Dessert choice
tk.Label(root, text="What dessert would you like:").grid(row=6, column=0, columnspan=2, sticky="w", padx=5, pady=5)
dessert_dropdown = ttk.Combobox(root)
dessert_dropdown.grid(row=7, column=0, columnspan=2, padx=5, pady=5)

# Submit button
submit_button = tk.Button(root, text="Submit Order")
submit_button.grid(row=8, column=0, columnspan=2, pady=10)

root.mainloop()
