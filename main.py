import tkinter as tk
import os

from welcome import show_welcome
from categories import show_categories
from questions import get_questions
from quiz_screen import show_quiz
from leaderboard import save_score, show_leaderboard


os.chdir(os.path.dirname(os.path.abspath(__file__)))

root = tk.Tk()
root.title("IQUBIX")
root.geometry("900x600")
root.resizable(False, False)
root.configure(bg="#101820")

player_name = ""


def start_game(name):

    global player_name

    if name.strip() == "":
        return

    player_name = name.strip()

    show_categories(root, player_name, start_quiz)


def start_quiz(category):

    selected_questions = get_questions(category)

    if not selected_questions:
        print("No questions found!")
        return

    show_quiz(
        root,
        player_name,
        category,
        selected_questions,
        finish_game
    )


def finish_game(name, category, score, total):

    # Save Player Score
    save_score(name, category, score, total)

    # Show Leaderboard
    show_leaderboard(
        root,
        back_to_categories
    )


def back_to_categories():

    show_categories(
        root,
        player_name,
        start_quiz
    )


# Start Application
show_welcome(root, start_game)

root.mainloop()