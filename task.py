import tkinter as tk
from tkinter import *
import time

running = False
counter = 0

def update_clock():
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    root.after(1000, update_clock)

def start():
    global running
    running = True
    count()

def stop():
    global running
    running = False

def reset():
    global counter
    counter = 0
    stopwatch_label.config(text="00:00:00")

def count():
    global counter
    if running:
        counter += 1

        hours = counter // 3600
        minutes = (counter % 3600) // 60
        seconds = counter % 60

        stopwatch_label.config(
            text=f"{hours:02}:{minutes:02}:{seconds:02}"
        )

        root.after(1000, count)

root = Tk()
root.title("Stopwatch and Clock")
root.geometry("400x300")
root.configure(bg="lightblue")

title = Label(root,
              text="Stopwatch & Clock",
              font=("Arial", 18, "bold"),
              bg="lightblue")
title.pack(pady=10)

clock_label = Label(root,
                    font=("Arial", 20),
                    bg="lightblue",
                    fg="darkblue")
clock_label.pack(pady=10)

stopwatch_label = Label(root,
                        text="00:00:00",
                        font=("Arial", 24),
                        bg="lightblue",
                        fg="red")
stopwatch_label.pack(pady=20)

frame = Frame(root, bg="lightblue")
frame.pack()

Button(frame, text="Start",
       command=start,
       width=10,
       bg="green",
       fg="white").grid(row=0, column=0, padx=5)

Button(frame, text="Stop",
       command=stop,
       width=10,
       bg="orange",
       fg="white").grid(row=0, column=1, padx=5)

Button(frame, text="Reset",
       command=reset,
       width=10,
       bg="red",
       fg="white").grid(row=0, column=2, padx=5)

update_clock()
root.mainloop()