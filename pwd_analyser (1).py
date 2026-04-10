import tkinter as tk
import re

def check_password_strength():
    password = entry.get()
    strength = 0
    feedback = []
    
    # Validation Logic
    if len(password) >= 12: strength += 2
    elif len(password) >= 8: strength += 1
    else: feedback.append("• Make it longer (12+ chars is best)")

    if re.search("[a-z]", password) and re.search("[A-Z]", password): strength += 1
    else: feedback.append("• Mix UPPER and lower case")

    if re.search("[0-9]", password): strength += 1
    else: feedback.append("• Add at least one number")

    if re.search("[!@#$%^&*]", password): strength += 1
    else: feedback.append("• Use a symbol (e.g., @, #, $)")

    # Result Display
    if strength <= 2:
        label_result.config(text="Strength: WEAK", fg="#e74c3c")
    elif strength <= 4:
        label_result.config(text="Strength: MEDIUM", fg="#f39c12")
    else:
        label_result.config(text="Strength: STRONG", fg="#27ae60")
    
    label_feedback.config(text="\n".join(feedback))

def toggle_password():
    entry.config(show="" if show_pass_var.get() else "*")

# GUI Window Setup
root = tk.Tk()
root.title("Cybersecurity Lab: Password Strength")
root.geometry("420x600") # Slightly wider for better text wrapping
root.configure(padx=25, pady=20)

tk.Label(root, text="Password Analyzer", font=("Arial", 18, "bold")).pack(pady=(0, 10))

# Entry Section
entry = tk.Entry(root, show="*", width=22, font=("Consolas", 14), justify="center", bg="#f4f4f4")
entry.pack(pady=10)

show_pass_var = tk.BooleanVar()
tk.Checkbutton(root, text="Show Password", variable=show_pass_var, command=toggle_password, font=("Arial", 9)).pack()

tk.Button(root, text="ANALYZE SECURITY", command=check_password_strength, 
          bg="#2c3e50", fg="white", font=("Arial", 10, "bold"), padx=20, pady=5).pack(pady=15)

label_result = tk.Label(root, text="", font=("Arial", 14, "bold"))
label_result.pack()

label_feedback = tk.Label(root, text="", font=("Arial", 9, "italic"), fg="#7f8c8d", justify="left")
label_feedback.pack(pady=10)

# --- ADJUSTED GUIDELINE FRAME ---
# LabelFrame with a specific border width (borderwidth=2) for better visibility
tips_frame = tk.LabelFrame(root, text=" Security Guidelines ", font=("Arial", 10, "bold"), 
                           padx=15, pady=15, borderwidth=2, relief="groove")
tips_frame.pack(fill="x", pady=(20, 10))

guidelines_text = (
    "1. Length is King: Aim for 12+ characters to increase complexity.\n\n"
    "2. Mix Types: Include uppercase, lowercase, numbers, and symbols.\n\n"
    "3. Be Unique: Avoid birthdays, common words, or patterns like '12345'.\n\n"
    "4. Security Tip: Never reuse passwords across different accounts."
)

# Using a specific font and color for a clean "justified" look
tk.Label(
    tips_frame, 
    text=guidelines_text, 
    font=("Arial", 9), 
    fg="#2c3e50", 
    justify="left", 
    wraplength=330,  # Matches the frame width to ensure text wraps neatly
    anchor="w"       # Anchors text to the West (left side)
).pack(fill="x")

root.mainloop()