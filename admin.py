import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
from database import cur
from config import BG, BTN
from common_info import gym_info, fees_structure, machines, supplements

def admin_window():
    win = tk.Tk()
    win.title("Admin Panel")
    win.geometry("500x350")
    win.config(bg=BG)

    tk.Label(win, text="ADMIN PANEL",
             bg=BG, fg=BTN,
             font=("Arial", 18, "bold")).pack(pady=10)

    frame = tk.Frame(win, bg=BG)
    frame.pack(pady=20)

    def view_members():
        cur.execute("SELECT * FROM members")
        data = cur.fetchall()
        if not data:
            messagebox.showinfo("Members", "No Members Found")
            return
        msg = ""
        for d in data:
            msg += f"{d[0]} | {d[1]} | {d[2]} | {d[3]} | BMI:{d[4]}\n"
        messagebox.showinfo("Members List", msg)

    buttons = [
        ("View Members", view_members),
        ("Gym Info", gym_info),
        ("Fees", fees_structure),
        ("Machines", machines),
        ("Supplements", supplements)
    ]

    r = c = 0
    for text, cmd in buttons:
        tk.Button(frame, text=text, bg=BTN, fg="white",
                  width=18, command=cmd).grid(row=r, column=c, padx=10, pady=8)
        c += 1
        if c == 2:
            c = 0
            r += 1

    def back_to_login():
        win.destroy()
        subprocess.Popen([sys.executable, "main.py"])

    tk.Button(win, text="⬅ Back to Login",
              bg="#f44336", fg="white",
              width=20, command=back_to_login).pack(pady=15)

    win.mainloop()
