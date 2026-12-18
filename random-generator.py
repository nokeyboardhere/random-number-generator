
import tkinter as tk
import random

# Generate a random number
def generate_number():
    number = random.randint(0, 100)
    number_label.config(text=str(number))

    # Reset the automatic timer
    root.after_cancel(timer_id[0])
    timer_id[0] = root.after(5000, generate_number)


# Main window
root = tk.Tk()
root.title("Random Number Generator")
root.geometry("500x350")
root.resizable(False, False)

# Background
root.configure(bg="#1e1e2e")

# Title
title_label = tk.Label(
    root,
    text="RANDOM NUMBER GENERATOR",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#1e1e2e"
)
title_label.pack(pady=(30, 10))

# Number display
number_label = tk.Label(
    root,
    text="--",
    font=("Arial", 100, "bold"),
    fg="#89b4fa",
    bg="#1e1e2e"
)
number_label.pack(expand=True)

# Generate button
generate_button = tk.Button(
    root,
    text="GENERATE NOW",
    font=("Arial", 14, "bold"),
    bg="#89b4fa",
    fg="#1e1e2e",
    activebackground="#74c7ec",
    relief="flat",
    padx=25,
    pady=12,
    command=generate_number
)
generate_button.pack(pady=(10, 30))

# Automatic timer
timer_id = [root.after(5000, generate_number)]

# Generate the first number immediately
generate_number()

# Run application
root.mainloop()

