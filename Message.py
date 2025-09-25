from tkinter import messagebox 
from tkinter import *
import tkinter as tk



def show_info():
    messagebox.showinfo("Information", "This is an info message!")

root = tk.Tk()
root.geometry("500x500")

tk.Button(root, text = "Show info", command = "show_info", width = 20).pack(pady = 10)


root.mainloop()