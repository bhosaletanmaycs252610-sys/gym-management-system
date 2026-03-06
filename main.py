import tkinter as tk
from tkinter import messagebox
from database import cur
from config import BG, FG, BTN
from admin import admin_window
from user import user_window

# ================= LOGIN FUNCTIONS =================

def admin_login():
    if admin_user.get() == "Tanmay" and admin_pass.get() == "9999":
        messagebox.showinfo("Success", "Admin Login Successful")
        root.destroy()
        admin_window()
    else:
        messagebox.showerror("Error", "Invalid Admin Login")

def user_login():
    u = user_user.get()
    p = user_pass.get()

    if u == "" or p == "":
        messagebox.showerror("Error", "Please enter Username and Password")
        return

    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (u, p))
    if cur.fetchone() and u != "Tanmay":
        messagebox.showinfo("Success", f"Welcome {u}")
        root.destroy()
        user_window(u)
    else:
        messagebox.showerror("Error", "Invalid User Login")

# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Power Fitness Gym Login")
root.geometry("420x400")
root.config(bg=BG)

# Title
tk.Label(root,
         text="POWER FITNESS GYM",
         bg=BG,
         fg=BTN,
         font=("Arial", 18, "bold")).pack(pady=10)

# Instruction Message
tk.Label(root,
         text="Please enter your Username and Password to Login",
         bg=BG,
         fg=FG,
         font=("Arial", 10)).pack(pady=5)

# ---------------- ADMIN LOGIN ----------------
tk.Label(root, text="Admin Login", bg=BG, fg=FG,
         font=("Arial", 12, "bold")).pack(pady=5)

tk.Label(root, text="Username", bg=BG, fg=FG).pack()
admin_user = tk.Entry(root)
admin_user.pack()

tk.Label(root, text="Password", bg=BG, fg=FG).pack()
admin_pass = tk.Entry(root, show="*")
admin_pass.pack()

tk.Button(root,
          text="Admin Login",
          bg="#f44336",
          fg="white",
          width=20,
          command=admin_login).pack(pady=10)

# ---------------- USER LOGIN ----------------
tk.Label(root, text="User Login", bg=BG, fg=FG,
         font=("Arial", 12, "bold")).pack(pady=10)

tk.Label(root, text="Username", bg=BG, fg=FG).pack()
user_user = tk.Entry(root)
user_user.pack()

tk.Label(root, text="Password", bg=BG, fg=FG).pack()
user_pass = tk.Entry(root, show="*")
user_pass.pack()

tk.Button(root,
          text="User Login",
          bg=BTN,
          fg="white",
          width=20,
          command=user_login).pack(pady=10)

root.mainloop()
