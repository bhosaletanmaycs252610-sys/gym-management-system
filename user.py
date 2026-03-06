import tkinter as tk
from tkinter import messagebox
import subprocess, sys
from database import cur, conn
from config import BG, FG, BTN
from common_info import gym_info, machines, supplements

def user_window(username):

    win = tk.Tk()
    win.title("User Panel")
    win.geometry("500x650")
    win.config(bg=BG)

    tk.Label(win, text="USER PANEL",
             bg=BG, fg=BTN,
             font=("Arial", 18, "bold")).pack(pady=10)

    labels = ["Name", "Age", "Mobile", "Plan", "Weight (kg)", "Height (m)"]
    entries = {}

    form = tk.Frame(win, bg=BG)
    form.pack(pady=10)

    for i, lbl in enumerate(labels):
        tk.Label(form, text=lbl, bg=BG, fg=FG).grid(row=i, column=0, pady=5)
        ent = tk.Entry(form)
        ent.grid(row=i, column=1, pady=5)
        entries[lbl] = ent

    def take_admission():
        try:
            bmi = round(float(entries["Weight (kg)"].get()) /
                        (float(entries["Height (m)"].get()) ** 2), 2)
            cur.execute("INSERT INTO members VALUES (?,?,?,?,?)",
                        (entries["Name"].get(),
                         entries["Age"].get(),
                         entries["Mobile"].get(),
                         entries["Plan"].get(),
                         bmi))
            conn.commit()
            messagebox.showinfo("Success", f"Admission Done\nBMI: {bmi}")
        except:
            messagebox.showerror("Error", "Invalid Data")

    def update_password():
        w = tk.Toplevel(win)
        w.title("Update Password")
        tk.Label(w, text="New Password").pack(pady=5)
        newp = tk.Entry(w, show="*")
        newp.pack(pady=5)

        def save():
            cur.execute("UPDATE users SET password=? WHERE username=?",
                        (newp.get(), username))
            conn.commit()
            messagebox.showinfo("Updated", "Password Updated")
            w.destroy()

        tk.Button(w, text="Save", bg=BTN, fg="white", command=save).pack(pady=10)

    def delete_account():
        if messagebox.askyesno("Confirm", "Delete your account?"):
            cur.execute("DELETE FROM users WHERE username=?", (username,))
            conn.commit()
            messagebox.showinfo("Deleted", "Account Deleted")
            win.destroy()
            subprocess.Popen([sys.executable, "main.py"])

    tk.Button(win, text="Take Admission", bg=BTN, fg="white",
              width=25, command=take_admission).pack(pady=5)
    tk.Button(win, text="Update Password", bg="#2196F3", fg="white",
              width=25, command=update_password).pack(pady=5)
    tk.Button(win, text="Delete Account", bg="#f44336", fg="white",
              width=25, command=delete_account).pack(pady=5)

    tk.Button(win, text="Gym Info", bg=BTN, fg="white",
              width=25, command=gym_info).pack(pady=5)
    tk.Button(win, text="Machines", bg=BTN, fg="white",
              width=25, command=machines).pack(pady=5)
    tk.Button(win, text="Supplements", bg=BTN, fg="white",
              width=25, command=supplements).pack(pady=5)

    def back():
        win.destroy()
        subprocess.Popen([sys.executable, "main.py"])

    tk.Button(win, text="⬅ Back to Login",
              bg="#9c27b0", fg="white",
              width=25, command=back).pack(pady=10)

    win.mainloop()
