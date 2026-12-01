import tkinter as tk
import json
import os

NAVY = "#101820"
CYAN = "#8EDCF0"
YELLOW = "#FEE715"
WHITE = "#FFFFFF"
BUTTON = "#263746"


def save_score(name, category, score, total):

    file_name = "scores.json"

    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            scores = json.load(file)
    else:
        scores = []

    scores.append({
        "name": name,
        "category": category,
        "score": score,
        "total": total
    })

    with open(file_name, "w") as file:
        json.dump(scores, file, indent=4)


def show_leaderboard(root, on_back):

    # Clear Previous Screen
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg=NAVY)

    # Title
    tk.Label(
        root,
        text="IQUBIX LEADERBOARD",
        font=("Arial", 26, "bold"),
        bg=NAVY,
        fg=CYAN
    ).pack(pady=25)

    file_name = "scores.json"

    # Load Scores
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            scores = json.load(file)
    else:
        scores = []

    # Sort Scores
    scores.sort(
        key=lambda item: (
            item["score"] / item["total"]
            if item["total"] > 0 else 0
        ),
        reverse=True
    )

    # Display Scores
    if not scores:

        tk.Label(
            root,
            text="No scores yet!",
            font=("Arial", 17),
            bg=NAVY,
            fg=WHITE
        ).pack(pady=30)

    else:

        for index, item in enumerate(scores[:10], start=1):

            text = (
                f"{index}. {item['name']}  |  "
                f"{item['category']}  |  "
                f"{item['score']}/{item['total']}"
            )

            tk.Label(
                root,
                text=text,
                font=("Arial", 14, "bold"),
                bg=BUTTON,
                fg=WHITE,
                width=55,
                pady=10
            ).pack(pady=5)

    # Back Button
    tk.Button(
        root,
        text="Back to Categories",
        font=("Arial", 14, "bold"),
        bg=YELLOW,
        fg=NAVY,
        width=22,
        cursor="hand2",
        command=on_back
    ).pack(pady=20)