import tkinter as tk
from tkinter import messagebox


window=tk.Tk()
window.title("Mail")
window.geometry("400x300")
window.configure(bg="#f9f5e3")
window.resizable(False,False)

def login():
    email=email_entry.get()
    password=password_entry.get()

    if email=="user@mail.com" and password=="1234":
        messagebox.showinfo("success","login yea!")
        show_mail_menu()
    else:
        messagebox.showerror("error","fail!")

def show_mail_menu():
    for widget in window.winfo_children():
        widget.destroy()

    tk.Label(window,text="Main Menu",font=("Courier New",20,"bold"),bg="#f9f5e3",fg="#ef798a").pack(pady=15)
    tk.Button(window,text="Inbox",font=("Courier New",12),width=20,bg="#ccf5ac",fg="#ef798a").pack(pady=5)
    tk.Button(window,text="Sent",font=("Courier New",12),width=20,bg="#ccf5ac",fg="#ef798a").pack(pady=5)
    tk.Button(window,text="New Mail",font=("courier New",12),width=20,bg="#ccf5ac",fg="#ef798a").pack(pady=5)
    


title=tk.Label(
    window,
    text="Mail Login",
    font=("Courier New",20,"bold"),
    bg="#f9f5e3",
    fg="#ef798a"
)
title.pack(pady=15)

email_label=tk.Label(
    window,
    text="Email",
    font=("Courier New",12),
    bg="#f9f5e3",
    fg="#ef798a"
)
email_label.pack()

email_entry=tk.Entry(
    window,
    width=30,
    fg="#ef798a"
)
email_entry.pack(pady=5)

password_label=tk.Label(
    window,
    text="Password",
    font=("Courier New",12),
    bg="#f9f5e3",
    fg="#ef798a",
)
password_label.pack()

password_entry=tk.Entry(
    window,
    width=30,
    show="*",
    fg="#ef798a"
)
password_entry.pack(pady=5)

login_button=tk.Button(
    window,
    text="Login",
    width=15,
    bg="#ccf5ac",
    fg="#d14081",
    command=login
)
login_button.pack(pady=15)


window.mainloop()
