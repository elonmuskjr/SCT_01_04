# app_key_logger.py
# Safe example: logs keystrokes only while this window has focus.
# Use only on machines you own or with explicit consent.

import tkinter as tk
from datetime import datetime
import os

LOGFILE = "keystrokes_log.txt"

def log_key(event):
    timestamp = datetime.utcnow().isoformat() + "Z"  # UTC ISO timestamp
    key_name = event.keysym
    char = event.char if event.char and event.char.isprintable() else ''
    entry = f"{timestamp}\tkeysym={key_name}\tchar={repr(char)}\n"
    with open(LOGFILE, "a", encoding="utf-8") as f:
        f.write(entry)
    
    text_widget.insert("end", entry)
    text_widget.see("end")

def on_close():
    root.destroy()
    print(f"Log saved to: {os.path.abspath(LOGFILE)}")

root = tk.Tk()
root.title("Safe Key Logger (window must be focused)")

instr = tk.Label(root, text="Type in this window. Keystrokes will be logged to keystrokes_log.txt")
instr.pack(padx=8, pady=6)

text_widget = tk.Text(root, height=15, width=80)
text_widget.pack(padx=8, pady=(0,8))

root.bind_all("<Key>", log_key)   # note: this binds while the Tk app is running; it still requires app focus

clear_btn = tk.Button(root, text="Clear display", command=lambda: text_widget.delete("1.0", "end"))
clear_btn.pack(pady=(0,8))

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()
