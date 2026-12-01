import tkinter as tk

NAVY = "#101820"
CYAN = "#8EDCF0"
YELLOW = "#FEE715"
WHITE = "#FFFFFF"
GREEN = "#28A745"


def show_results(root, player_name, category, score, total, on_finish=None):

    for widget in root.winfo_children():
        widget.destroy()

    percentage = (score / total) * 100 if total > 0 else 0

    root.configure(bg=NAVY)

    tk.Label(
        root,
        text="QUIZ COMPLETED!",
        font=("Arial", 28, "bold"),
        bg=NAVY,
        fg=CYAN
    ).pack(pady=35)

    tk.Label(
        root,
        text=f"Player: {player_name}",
        font=("Arial", 17, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=8)

    tk.Label(
        root,
        text=f"Category: {category}",
        font=("Arial", 15),
        bg=NAVY,
        fg=YELLOW
    ).pack(pady=8)

    tk.Label(
        root,
        text=f"Your Score: {score} / {total}",
        font=("Arial", 24, "bold"),
        bg=NAVY,
        fg=GREEN
    ).pack(pady=18)

    tk.Label(
        root,
        text=f"Success Rate: {percentage:.1f}%",
        font=("Arial", 18),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=8)

    tk.Button(
        root,
        text="Finish",
        font=("Arial", 14, "bold"),
        bg=YELLOW,
        fg=NAVY,
        width=18,
        command=on_finish
    ).pack(pady=15)