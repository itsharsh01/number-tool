import tkinter as tk
from tkinter import messagebox

def check_palindrome():
    num = entry.get()
    if not num.isdigit():
        messagebox.showerror("Error", "Please enter a valid number.")
        return
    reversed_num = num[::-1]
    result_text = f"Reversed number: {reversed_num}\n"
    if num == reversed_num:
        result_text += "The number is a palindrome."
    else:
        result_text += "The number is not a palindrome."
    result_label.config(text=result_text)

# Create the main window
root = tk.Tk()
root.title("Number Palindrome Checker")

# Create widgets
instruction_label = tk.Label(root, text="Enter a number:")
instruction_label.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=5)

check_button = tk.Button(root, text="Check", command=check_palindrome)
check_button.pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

exit_button = tk.Button(root, text="Exit", command=root.quit)
exit_button.pack(pady=10)

# Start the GUI event loop
root.mainloop()