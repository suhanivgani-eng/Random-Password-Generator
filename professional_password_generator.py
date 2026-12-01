
import tkinter as tk
from tkinter import ttk, messagebox
import secrets
import string


def generate_password():
    try:
        print("Generate button clicked!")

        # Get password length
        length = int(length_var.get())

        if length < 8:
            messagebox.showwarning(
                "Invalid Length",
                "Password must be at least 8 characters."
            )
            return

        # Get selected character types
        character_sets = []

        if uppercase_var.get():
            character_sets.append(string.ascii_uppercase)

        if lowercase_var.get():
            character_sets.append(string.ascii_lowercase)

        if numbers_var.get():
            character_sets.append(string.digits)

        if symbols_var.get():
            character_sets.append(string.punctuation)

        if len(character_sets) < 2:
            messagebox.showwarning(
                "Selection Required",
                "Please select at least two character types."
            )
            return

        # Ensure at least one character from each selected type
        password_chars = [
            secrets.choice(charset) for charset in character_sets
        ]

        # Combine selected character sets
        all_characters = "".join(character_sets)

        # Fill the remaining password length
        for _ in range(length - len(password_chars)):
            password_chars.append(secrets.choice(all_characters))

        # Shuffle characters
        secrets.SystemRandom().shuffle(password_chars)

        password = "".join(password_chars)

        print("Generated password:", password)

        # Display password
        password_entry.config(state="normal")
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
        password_entry.config(state="readonly")

        # Update strength
        if length >= 16 and len(character_sets) >= 3:
            strength = "Strong"
        elif length >= 12:
            strength = "Medium"
        else:
            strength = "Basic"

        strength_label.config(
            text="Password Strength: " + strength
        )

        print("Password displayed successfully!")

    except Exception as error:
        print("ERROR:", error)
        messagebox.showerror("Generation Error", str(error))


def copy_password():
    password = password_entry.get()

    if not password:
        messagebox.showwarning(
            "No Password",
            "Generate a password first."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo(
        "Success",
        "Password copied successfully!"
    )


# Main window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("520x700")
root.configure(bg="#172033")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 21, "bold"),
    bg="#172033",
    fg="#38bdf8"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Create your own secure password",
    font=("Arial", 11),
    bg="#172033",
    fg="white"
)
subtitle.pack(pady=5)

# Main frame
frame = tk.Frame(
    root,
    bg="#243047",
    padx=25,
    pady=20
)
frame.pack(padx=30, pady=15, fill="both", expand=True)

# Password length
tk.Label(
    frame,
    text="Password Length",
    font=("Arial", 12, "bold"),
    bg="#243047",
    fg="white"
).pack(anchor="w")

length_var = tk.StringVar(value="12")

length_entry = tk.Entry(
    frame,
    textvariable=length_var,
    font=("Arial", 12),
    width=12,
    justify="center"
)
length_entry.pack(anchor="w", pady=10)

# Character options
tk.Label(
    frame,
    text="Choose Character Types",
    font=("Arial", 12, "bold"),
    bg="#243047",
    fg="white"
).pack(anchor="w", pady=10)

uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

for text, variable in [
    ("Uppercase Letters (A-Z)", uppercase_var),
    ("Lowercase Letters (a-z)", lowercase_var),
    ("Numbers (0-9)", numbers_var),
    ("Symbols (!@#$%)", symbols_var)
]:
    ttk.Checkbutton(
        frame,
        text=text,
        variable=variable
    ).pack(anchor="w", pady=5)

# Generate button
generate_button = tk.Button(
    frame,
    text="GENERATE PASSWORD",
    command=generate_password,
    bg="#0284c7",
    fg="white",
    font=("Arial", 12, "bold"),
    relief="flat",
    pady=12,
    cursor="hand2"
)
generate_button.pack(fill="x", pady=20)

# Password output
tk.Label(
    frame,
    text="Your Generated Password",
    font=("Arial", 11, "bold"),
    bg="#243047",
    fg="white"
).pack(anchor="w")

password_entry = tk.Entry(
    frame,
    font=("Consolas", 13),
    justify="center",
    state="readonly",
    readonlybackground="white",
    fg="black"
)
password_entry.pack(fill="x", pady=12, ipady=8)

# Copy button
copy_button = tk.Button(
    frame,
    text="COPY PASSWORD",
    command=copy_password,
    bg="#16a34a",
    fg="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    pady=10,
    cursor="hand2"
)
copy_button.pack(fill="x", pady=5)

# Strength indicator
strength_label = tk.Label(
    frame,
    text="Password Strength: Not Generated",
    font=("Arial", 11, "bold"),
    bg="#243047",
    fg="#facc15"
)
strength_label.pack(pady=15)

# Footer
tk.Label(
    root,
    text="Python | Tkinter | Secrets",
    font=("Arial", 9),
    bg="#172033",
    fg="#94a3b8"
).pack(pady=10)

root.mainloop()
