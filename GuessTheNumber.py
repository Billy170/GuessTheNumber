from ttkthemes import ThemedTk
import tkinter as tk
from tkinter import ttk
import random

win = ThemedTk(theme="ubuntu")
win.resizable(False, False)
win.title("Guess The Number_ph_billy_MPA")
win.geometry("650x500")

secret = 0
tries = 0

uparrow = tk.PhotoImage(file="2.png")
downarrow = tk.PhotoImage(file="1.png")
correct = tk.PhotoImage(file="3.png")
die = tk.PhotoImage(file="4.png")


def Exit():
    win.destroy()

def Random():
    global secret, tries
    tries = 0
    triesLbl.config(text="Tries: 0")

    level = diff.get()

    if level == 1:
        secret = random.randint(0, 50)
        msg = "Randomized! Range: 0–50"
    elif level == 2:
        secret = random.randint(0, 100)
        msg = "Randomized! Range: 0–100"
    else:
        secret = random.randint(0, 200)
        msg = "Randomized! Range: 0–200"

    entry.config(state="normal")
    entry.delete(0, tk.END)

    PicLbl.config(image=die)
    statusLbl.config(text=msg, fg="#e60808")
    win.after(1000, lambda: statusLbl.config(fg="#5536a5"))


def Game(event=None):
    global tries, secret

    num = entry.get().strip()
    if not num.isdigit():
        entry.delete(0, tk.END)
        return

    guess = int(num)
    tries += 1
    triesLbl.config(text=f"Tries: {tries}")

    if guess < secret:
        PicLbl.config(image=uparrow)
    elif guess > secret:
        PicLbl.config(image=downarrow)
    else:
        PicLbl.config(image=correct)
        entry.config(state="disabled")
        statusLbl.config(text=f"Correct! You found it in {tries} tries!", fg="green")

    entry.delete(0, tk.END)


statusLbl = tk.Label(
    win,text="",font=("Helvetica", 12),fg="#5536a5")
statusLbl.pack(pady=5)

titleLbl = tk.Label(
    win,text="Guess The Number",fg="#5536a5",font=("Helvetica", 22, "bold"))
titleLbl.pack(pady=10)

instr = tk.Label(
    win, fg="#5536a5", font=("Helvetica", 12), text="Try to guess the secret number!\nChoose a difficulty and press Randomize.")
instr.pack()

diff = tk.IntVar(value=2)

frmDif = tk.Frame(win)
frmDif.pack(pady=10)

ttk.Radiobutton(frmDif, text="Easy (0-50)", value=1, variable=diff).grid(row=0, column=0, padx=10)
ttk.Radiobutton(frmDif, text="Normal (0-100)", value=2, variable=diff).grid(row=0, column=1, padx=10)
ttk.Radiobutton(frmDif, text="Hard (0-200)", value=3, variable=diff).grid(row=0, column=2, padx=10)

entry = ttk.Entry(win, width=12, justify="center", font=("Helvetica", 12),state = "disabled")
entry.pack(pady=10)
entry.bind("<Return>", Game)

PicLbl = tk.Label(win, image=die)
PicLbl.pack(pady=10)

frmBtns = tk.Frame(win)
frmBtns.pack(pady=10)

ttk.Button(frmBtns, text="Exit", command=Exit).grid(row=0, column=0, padx=20)
ttk.Button(frmBtns, text="Randomize", command=Random).grid(row=0, column=1, padx=20)

triesLbl = tk.Label(
    win,text="Tries: 0", font=("Helvetica", 14, "bold"),fg="#5536a5")
triesLbl.pack(pady=10)

bLbl = tk.Label( win, text="Created_by_Billy_MPA",font=("Helvetica", 7, "bold"), fg="#44424f")
bLbl.pack(pady=12)

win.mainloop()