"""
     Visible Keystroke Logger
----------------------------------------
"""

import tkinter as tk
from datetime import datetime

LOG_FILE = "keystroke_log.txt"


class VisibleKeyLogger:
    def __init__(self, root):
        self.root = root
        self.root.title("Visible Keystroke Logger")
        self.root.geometry("500x400")

        tk.Label(
            root,
            text="Type below. Every keypress is logged, with a timestamp,\n"
                 "ONLY while this window is open and focused.",
            font=("Arial", 11),
            pady=10,
        ).pack()

        self.text_box = tk.Text(root, height=8, font=("Consolas", 12))
        self.text_box.pack(padx=10, pady=5, fill="both", expand=True)
        self.text_box.bind("<KeyPress>", self.log_key)

        tk.Label(root, text="Live log (also saved to keystroke_log.txt):").pack()

        self.log_display = tk.Text(root, height=8, font=("Consolas", 9), bg="#f0f0f0")
        self.log_display.pack(padx=10, pady=5, fill="both", expand=True)
        self.log_display.config(state="disabled")

        # Fresh log file each run, clearly labeled
        with open(LOG_FILE, "w") as f:
            f.write(f"Keystroke log started {datetime.now()}\n")
            f.write("(Only keys typed into the app window are recorded)\n\n")

    def log_key(self, event):
        key = event.keysym
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] Key pressed: {key}\n"

        # Write to file
        with open(LOG_FILE, "a") as f:
            f.write(entry)

        # Show on screen so the user always knows what's being logged
        self.log_display.config(state="normal")
        self.log_display.insert(tk.END, entry)
        self.log_display.see(tk.END)
        self.log_display.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = VisibleKeyLogger(root)
    root.mainloop()
