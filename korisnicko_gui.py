import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


window=tk.Tk()
window.title("Mail")
window.geometry("600x400")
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
    tk.Button(window,text="Inbox",font=("Courier New",12),width=20,bg="#ccf5ac",fg="#ef798a",command=show_inbox).pack(pady=5)
    tk.Button(window,text="Sent",font=("Courier New",12),width=20,bg="#ccf5ac",fg="#ef798a",command=show_sent).pack(pady=5)
    tk.Button(window,text="New Mail",font=("courier New",12),width=20,bg="#ccf5ac",fg="#ef798a",command=show_new_mail).pack(pady=5)
    tk.Button(window,text="Log out",font=("courier new",12),bg="#d14081",fg="#f9f5e3",command=window.destroy).pack(pady=20)

def show_inbox():
    for widget in window.winfo_children():
        widget.destroy()
    tk.Button(window,text="Return",font=("Courier New",10,"bold"),bg="#d14081",fg="#f9f5e3",command=show_mail_menu).pack(anchor="nw",padx=5,pady=0)
    tk.Label(window,text="Inbox",font=("Courier New",20,"bold"),bg="#f9f5e3",fg="#ef798a").pack(anchor="n",pady=(0,15))
    container=tk.Frame(window,bg="#ccf5ac")
    container.pack(fill="both",expand=True,padx=20,pady=10)
    scroll=tk.Scrollbar(container)
    scroll.pack(side="right",fill="y")
    style=ttk.Style()
    style.theme_use("default")
    style.configure("Treeview",background="#f9f5e3",foreground="#333333",fieldbackground="#f9f5e3",rowheight=30,font=("courier new",11))
    style.configure("Treeview.Heading",background="#ccf5ac",foreground="#ef798a",font=("courier new",11,"bold"))
    style.map("Treeview",background=[("selected","#ccf5ac")],foreground=[("selected","#ef798a")])
    columns=("sender","subject")
    tree=ttk.Treeview(container,columns=columns,show="headings",yscrollcommand=scroll.set)
    tree.heading("sender",text="from")
    tree.heading("subject",text="subject")
    tree.column("sender",width=120)
    tree.column("subject",width=200)
    tree.pack(fill="both",expand=True)
    scroll.config(command=tree.yview)
    

def show_sent():
    for widget in window.winfo_children():
        widget.destroy()
    tk.Button(window,text="Return",font=("Courier New",10,"bold"),bg="#d14081",fg="#f9f5e3",command=show_mail_menu).pack(anchor="nw",padx=5,pady=0)
    tk.Label(window,text="Sent",font=("Courier New",20,"bold"),bg="#f9f5e3",fg="#ef798a").pack(anchor="n",pady=(0,15))
    container=tk.Frame(window,bg="#ccf5ac")
    container.pack(fill="both",expand=True,padx=20,pady=10)
    scroll=tk.Scrollbar(container)
    scroll.pack(side="right",fill="y")
    style=ttk.Style()
    style.theme_use("default")
    style.configure("Treeview",background="#f9f5e3",foreground="#333333",fieldbackground="#f9f5e3",rowheight=30,font=("courier new",11))
    style.configure("Treeview.Heading",background="#ccf5ac",foreground="#ef798a",font=("courier new",11,"bold"))
    style.map("Treeview",background=[("selected","#ccf5ac")],foreground=[("selected","#ef798a")])
    columns=("sender","subject")
    tree=ttk.Treeview(container,columns=columns,show="headings",yscrollcommand=scroll.set)
    tree.heading("sender",text="to")
    tree.heading("subject",text="subject")
    tree.column("sender",width=120)
    tree.column("subject",width=200)
    tree.pack(fill="both",expand=True)
    scroll.config(command=tree.yview)


def show_new_mail():
    for widget in window.winfo_children():
        widget.destroy()
    tk.Button(window,text="Return",font=("Courier New",10,"bold"),bg="#d14081",fg="#f9f5e3",command=show_mail_menu).pack(anchor="nw",padx=5,pady=0)
    tk.Label(window,text="New Mail",font=("Courier New",20,"bold"),bg="#f9f5e3",fg="#ef798a").pack(anchor="n",pady=(0,15))
    form=tk.Frame(window,bg="#ccf5ac")
    form.pack(padx=30,fill="x")
    tk.Label(form,text="To",font=("Courier New",12),bg="#ccf5ac",fg="#d14081").pack(anchor="w")
    tk.Entry(form,width=35,font=("Courier New",11),bg="#f9f5e3",fg="#ef798a").pack(pady=(0,10))
    tk.Label(form,text="Subject",font=("Courier New",12),bg="#ccf5ac",fg="#d14081").pack(anchor="w")
    tk.Entry(form,width=35,font=("courier new",11),bg="#f9f5e3",fg="#ef798a").pack(pady=(0,10))
    tk.Label(form,text="Message",font=("courier new",12,),bg="#ccf5ac",fg="#d14081").pack(anchor="w")
    tk.Text(form,height=6,width=35,font=("courier new",11),bg="#f9f5e3",fg="#ef798a").pack(pady=(0,15))
    tk.Button(window,text="Send",font=("Courier new",12,"bold"),bg="#d14081",fg="#f9f5e3",width=15).pack(pady=10)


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

