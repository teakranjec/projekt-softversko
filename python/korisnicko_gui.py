
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime
import subprocess
import threading


import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

DATA_DIR = os.path.join(BASE_DIR, "data")

USERS_FILE = os.path.join(DATA_DIR, "users.txt")
JAVA_DIR = os.path.join(BASE_DIR, "java")
LIB_KRIPTO = os.path.join(JAVA_DIR, "libkripto.so")


if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)



window=tk.Tk()
window.title("Mail")
window.geometry("600x400")
window.configure(bg="#f9f5e3")
window.resizable(False,False)

def check_credentials(email, password):
    try:
        with open(USERS_FILE, "r") as f:
            for line in f:
                parts = line.strip().split("|")
                # parts[0] je email, parts[1] je lozinka
                if parts[0] == email and parts[1] == password:
                    return True
    except FileNotFoundError:
        messagebox.showerror("Error", "Baza korisnika nije pronađena!")
    return False

#za dohvacanje current usera
def get_user_network_data(email):
    try:
        with open(USERS_FILE, "r") as f:
            for line in f:
                parts = line.strip().split("|")
                if parts[0] == email:
                    # parts[2] je IP, parts[3] je port
                    return parts[2], parts[3]
    except Exception:
        pass
    return "127.0.0.1", "6001" # Default ako ne nađe

def start_java_engine(email, port):
    def run():
        # Pokreće Javu na Windowsima s portom koji je u users.txt
        java_file = os.path.join(JAVA_DIR, "JavaPeer.java")
        cmd = ["java",f"-Djava.library.path={JAVA_DIR}","-cp", JAVA_DIR, "JavaPeer", email, port]
        subprocess.run(cmd,cwd =BASE_DIR, shell=True)
    
    # Pokrećemo u pozadini da GUI ne zablokira
    threading.Thread(target=run, daemon=True).start()

def login():
    email=email_entry.get()
    password=password_entry.get()

    if check_credentials(email, password):
        messagebox.showinfo("success","login yea!")
        global current_user, current_ip, current_port
        current_user = email
        current_ip, current_port = get_user_network_data(email)
        show_mail_menu()
        start_java_engine(current_user, current_port)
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

def view_message_sent(contact, subject, full_message):
    for widget in window.winfo_children():
        widget.destroy()
    
    # Gumb za povratak
    tk.Button(window, text="← Back to Menu", font=("Courier New", 10, "bold"), 
              bg="#d14081", fg="#f9f5e3", command=show_mail_menu).pack(anchor="nw", padx=10, pady=10)
    
    tk.Label(window, text="Message View", font=("Courier New", 18, "bold"), bg="#f9f5e3", fg="#ef798a").pack(pady=5)

    # Okvir za detalje
    details_frame = tk.Frame(window, bg="#ccf5ac", padx=15, pady=15)
    details_frame.pack(fill="both", expand=True, padx=20, pady=10)

    tk.Label(details_frame, text=f"To: {contact}", font=("Courier New", 11, "bold"), bg="#ccf5ac",fg="#d14081", anchor="w").pack(fill="x")
    tk.Label(details_frame, text=f"Subject: {subject}", font=("Courier New", 11, "bold"), bg="#ccf5ac",fg="#d14081", anchor="w").pack(fill="x", pady=(0, 10))
    
    # Text polje za poruku (readonly)
    msg_area = tk.Text(details_frame, font=("Courier New", 11), bg="#f9f5e3", fg="#ef798a", height=10, wrap="word")
    msg_area.insert("1.0", full_message)
    msg_area.config(state="disabled")
    msg_area.pack(fill="both", expand=True)

def view_message_inbox(contact, subject, full_message):
    for widget in window.winfo_children():
        widget.destroy()
    
    # Gumb za povratak
    tk.Button(window, text="← Back to Menu", font=("Courier New", 10, "bold"), 
              bg="#d14081", fg="#f9f5e3", command=show_mail_menu).pack(anchor="nw", padx=10, pady=10)
    
    tk.Label(window, text="Message View", font=("Courier New", 18, "bold"), bg="#f9f5e3", fg="#ef798a").pack(pady=5)

    # Okvir za detalje
    details_frame = tk.Frame(window, bg="#ccf5ac", padx=15, pady=15)
    details_frame.pack(fill="both", expand=True, padx=20, pady=10)

    tk.Label(details_frame, text=f"From: {contact}", font=("Courier New", 11, "bold"), bg="#ccf5ac",fg="#d14081", anchor="w").pack(fill="x")
    tk.Label(details_frame, text=f"Subject: {subject}", font=("Courier New", 11, "bold"), bg="#ccf5ac",fg="#d14081", anchor="w").pack(fill="x", pady=(0, 10))
    
    # Text polje za poruku (readonly)
    msg_area = tk.Text(details_frame, font=("Courier New", 11), bg="#f9f5e3", fg="#ef798a", height=10, wrap="word")
    msg_area.insert("1.0", full_message)
    msg_area.config(state="disabled")
    msg_area.pack(fill="both", expand=True)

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
    style.configure("Treeview",background="#f9f5e3",foreground="#ef798a",fieldbackground="#f9f5e3",rowheight=30,font=("courier new",11))
    style.configure("Treeview.Heading",background="#ccf5ac",foreground="#ef798a",font=("courier new",11,"bold"))
    style.map("Treeview",background=[("selected","#ccf5ac")],foreground=[("selected","#ef798a")])
    columns=("time","sender","subject","message")
    tree=ttk.Treeview(container,columns=columns,show="headings",yscrollcommand=scroll.set)
    tree.heading("sender",text="from")
    tree.heading("subject",text="subject")
    tree.heading("message",text="message")
    tree.heading("time",text="time")
    tree.column("time",width=150)
    tree.column("sender",width=50)
    tree.column("subject",width=100)
    tree.column("message",width=150)
    tree.pack(fill="both",expand=True)
    scroll.config(command=tree.yview)
    tree.tag_configure('parni', background='#f9f5e3') 
    tree.tag_configure('neparni', background='#ccf5ac')  
    inbox_file = os.path.join(DATA_DIR, f"{current_user}_inbox.txt")
    try:
        with open(inbox_file, "r") as f:
            #ovo
            for i,line in enumerate(f):
                parts = line.strip().split("|")
                if len(parts) >= 5:
                    # parts[0] = pošiljatelj, parts[3] = subject
                    # tree.insert stavlja te podatke u tablicu
                    #ovo
                    tag='parni'if i % 2==0 else 'neparni'
                    tree.insert("", "end", values=(parts[2], parts[0], parts[3], parts[4]), tags=(tag,))
    except FileNotFoundError:
        # Ako datoteka ne postoji (nema poruka), ne radimo ništa
        pass
    def on_double_click(event):
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])
            vals = item['values']
            view_message_inbox(vals[1], vals[2], vals[3])

    tree.bind("<Double-1>", on_double_click)
    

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
    style.configure("Treeview",background="#f9f5e3",foreground="#ef798a",fieldbackground="#f9f5e3",rowheight=30,font=("courier new",11))
    style.configure("Treeview.Heading",background="#ccf5ac",foreground="#ef798a",font=("courier new",11,"bold"))
    style.map("Treeview",background=[("selected","#ccf5ac")],foreground=[("selected","#ef798a")])
    columns=("time","sender","subject","message")
    tree=ttk.Treeview(container,columns=columns,show="headings",yscrollcommand=scroll.set)
    tree.heading("sender",text="to")
    tree.heading("subject",text="subject")
    tree.heading("message",text="message")
    tree.heading("time",text="Time")
    tree.column("time",width=150)
    tree.column("sender",width=50)
    tree.column("subject",width=100)
    tree.column("message",width=150)
    tree.pack(fill="both",expand=True)
    scroll.config(command=tree.yview)
    tree.tag_configure('parni', background='#f9f5e3') 
    tree.tag_configure('neparni', background='#ccf5ac')
    sent_file = os.path.join(DATA_DIR, f"{current_user}_sent.txt")
    try:
        with open(sent_file, "r") as f:
            for i,line in enumerate(f):
                parts = line.strip().split("|")
                if len(parts) >= 5:
                    # parts[0] = pošiljatelj, parts[3] = subject
                    # tree.insert stavlja te podatke u tablicu
                    tag='parni'if i % 2==0 else 'neparni'
                    tree.insert("", "end", values=(parts[2], parts[1], parts[3], parts[4]),tags=(tag,))
    except FileNotFoundError:
        # Ako datoteka ne postoji (nema poruka), ne radimo ništa
        pass
    def on_double_click(event):
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])
            vals = item['values']
            view_message_sent(vals[1], vals[2], vals[3])

    tree.bind("<Double-1>", on_double_click)
    

def show_new_mail():
    for widget in window.winfo_children():
        widget.destroy()
    tk.Button(window,text="Return",font=("Courier New",10,"bold"),bg="#d14081",fg="#f9f5e3",command=show_mail_menu).pack(anchor="nw",padx=5,pady=0)
    tk.Label(window,text="New Mail",font=("Courier New",20,"bold"),bg="#f9f5e3",fg="#ef798a").pack(anchor="n",pady=(0,15))
    form = tk.Frame(window, bg="#ccf5ac")
    form.pack(padx=30, fill="x")
    
    tk.Label(form, text="To", font=("Courier New", 12), bg="#ccf5ac", fg="#d14081").pack(anchor="w")
    # OVDJE JE BITNO: Spremi u varijablu to_entry
    to_entry = tk.Entry(form, width=35, font=("Courier New", 11), bg="#f9f5e3", fg="#ef798a")
    to_entry.pack(pady=(0, 10))
    
    tk.Label(form, text="Subject", font=("Courier New", 12), bg="#ccf5ac", fg="#d14081").pack(anchor="w")
    # OVDJE JE BITNO: Spremi u varijablu subject_entry
    subject_entry = tk.Entry(form, width=35, font=("courier new", 11), bg="#f9f5e3", fg="#ef798a")
    subject_entry.pack(pady=(0, 10))
    
    tk.Label(form, text="Message", font=("courier new", 12,), bg="#ccf5ac", fg="#d14081").pack(anchor="w")
    # OVDJE JE BITNO: Spremi u varijablu message_text
    message_text = tk.Text(form, height=6, width=35, font=("courier new", 11), bg="#f9f5e3", fg="#ef798a")
    message_text.pack(pady=(0, 15))

    def send_action():
        # Sada će ove varijable biti prepoznate jer su definirane iznad u istoj show_new_mail funkciji
        to_email = to_entry.get().strip()
        subject = subject_entry.get().strip()
        msg_body = message_text.get("1.0", tk.END).strip()
        
        if to_email and subject and msg_body:
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            new_msg = f"{current_user}|{to_email}|{timestamp}|{subject}|{msg_body}\n"
            sent_file = os.path.join(DATA_DIR, f"{current_user}_sent.txt")
            outbox_file = os.path.join(DATA_DIR, f"{current_user}_outbox.txt")
            
            # 1. Zapiši u sent.txt (Za tvoj prikaz u GUI-ju - ovo NE brišemo)
            with open(sent_file, "a") as f:
                f.write(new_msg)
            
            # 2. Zapiši u outbox.txt (Za Javu - ovo će Java obrisati kad pošalje)
            with open(outbox_file, "a") as f:
                f.write(new_msg)
            
            messagebox.showinfo("Sent", "Message saved and queued for sending!")
            show_mail_menu()
        else:
            messagebox.showwarning("Warning", "Fill in all fields!")

    tk.Button(window, text="Send", font=("Courier new", 12, "bold"), bg="#d14081", fg="#f9f5e3", width=15, command=send_action).pack(pady=10)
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
