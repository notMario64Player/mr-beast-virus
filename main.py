import ctypes
import os
import random
from playsound3 import playsound
from PIL import Image, ImageTk
import tkinter as tk
import webbrowser
import threading
import sys

def resource_path(relative_path):
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

mrjpg = resource_path("mrbeast.jpg")
ctypes.windll.user32.SystemParametersInfoW(20, 0, os.path.abspath(mrjpg), 3)
mraudio = resource_path("mrbeast.mp3")
webbrowser.open("https://www.tiktok.com/@realmario64player")

def loopaudio():
    while True:
        playsound(mraudio)

threading.Thread(target=loopaudio, daemon=True).start()

root = tk.Tk()
root.withdraw()

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

pilimage = Image.open(mrjpg)
iconimage = ImageTk.PhotoImage(pilimage)
resizedimage = pilimage.resize((300, 200), Image.Resampling.LANCZOS)
tkimage = ImageTk.PhotoImage(resizedimage)

def spawnwindow():
    win = tk.Toplevel(root)
    win.title("Mrbeast")
    win.iconphoto(False, iconimage)

    label = tk.Label(win, image=tkimage)
    label.pack(pady=10)

    win.update_idletasks()
    win_width = win.winfo_width()
    win_height = win.winfo_height()

    x = random.randint(0, max(1, screen_width - win_width))
    y = random.randint(0, max(1, screen_height - win_height))
    win.geometry(f"+{x}+{y}")

    dx = random.choice([-6, -4, 4, 6])
    dy = random.choice([-6, -4, 4, 6])

    def bounce():
        nonlocal x, y, dx, dy
        if not win.winfo_exists():
            return

        x += dx
        y += dy

        if x <= 0:
            x = 0
            dx = abs(dx)
        elif x + win_width >= screen_width:
            x = screen_width - win_width
            dx = -abs(dx)

        if y <= 0:
            y = 0
            dy = abs(dy)
        elif y + win_height >= screen_height:
            y = screen_height - win_height
            dy = -abs(dy)

        win.geometry(f"+{x}+{y}")
        win.after(2, bounce)

    def on_close():
        win.destroy()
        spawnwindow()
        spawnwindow()

    win.protocol("WM_DELETE_WINDOW", on_close)
    bounce()

spawnwindow()
root.mainloop()
