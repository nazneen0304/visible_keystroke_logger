# Visible Keystroke Logger — Task 04

A safe, educational alternative to a traditional keylogger, built for an internship task on keystroke logging and file I/O.

## Background: What is a keylogger?

A keylogger is a program that secretly records every keystroke typed on a device — passwords, private messages, banking details, all of it.

Real keyloggers are considered malware because of *how* they operate:

- They hook into the operating system's input layer, capturing keystrokes across every app running on the device, not just one program
- They run silently in the background with no visible window or icon, so the user has no indication they're active
- They often hide their own process and are built to survive reboots, making them hard to detect or remove
- They save logs to a hidden file or send them remotely to whoever installed them, without the device owner's knowledge or consent

## Why a real keylogger wasn't built for this task

The defining problem with a keylogger isn't the technical skill involved — it's that it operates entirely without the device owner's consent. A keylogger built "just for practice" runs identically to one built to steal a real password; the code doesn't distinguish intent, only deployment does. That's why keyloggers are treated as malware regardless of stated purpose, and why installing monitoring software on a device without consent is a criminal offense (wiretapping / computer misuse laws) in most countries.

## What was built instead

This repo contains a **visible keystroke logger** — it demonstrates the same underlying skills (event handling, timestamps, writing to a file) but with none of the surveillance capability of a real keylogger.

**How it's different from a real keylogger:**

| Real keylogger | This project |
|---|---|
| Captures keys system-wide, across all apps | Only captures keys typed into its own text box |
| Runs hidden, no visible window | Runs in a visible window with a live on-screen log |
| Persists in the background, survives reboots | Stops instantly when the window is closed |
| Logs are hidden from the user | Logs are shown live on screen, as well as saved to file |

## How it works

- `text_box.bind("<KeyPress>", self.log_key)` — hooks into tkinter's key event system, scoped only to one on-screen widget
- Each keypress is timestamped using `datetime.now()`
- Every event is appended to `keystroke_log.txt` via file I/O
- A second text box mirrors the log in real time, so there's never a gap between what's captured and what's visible to the user

## Requirements

- Python 3
- tkinter (included with most standard Python installs; on Linux: `sudo apt install python3-tk`)

## Running it

```bash
python visible_keystroke_logger.py
```

Type into the top text box — each keypress is logged with a timestamp, shown live below, and saved to `keystroke_log.txt` in the same folder.

## Files

- `visible_keystroke_logger.py` — the application
- `keystroke_log.txt` — generated automatically when the app runs
