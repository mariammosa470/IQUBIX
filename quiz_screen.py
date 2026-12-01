import tkinter as tk
from tkinter import ttk

from game_logic import calculate_score
from results import show_results

# IQUBIX Colors
NAVY = "#101820"
CYAN = "#8EDCF0"
YELLOW = "#FEE715"
WHITE = "#FFFFFF"
BUTTON = "#263746"
GREEN = "#28A745"
RED = "#DC3545"


def show_quiz(root, player_name, category, questions_list, on_finish=None):

    current_question = 0
    score = 0
    time_left = 15
    timer_id = None
    answered = False

    # Clear Screen
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg=NAVY)

    # Title
    tk.Label(
        root,
        text="IQUBIX",
        font=("Arial", 27, "bold"),
        bg=NAVY,
        fg=CYAN
    ).pack(pady=10)

    tk.Label(
        root,
        text=category,
        font=("Arial", 16, "bold"),
        bg=NAVY,
        fg=YELLOW
    ).pack(pady=5)

    question_number = tk.Label(
        root,
        text="",
        font=("Arial", 14, "bold"),
        bg=NAVY,
        fg=WHITE
    )
    question_number.pack(pady=5)

    # Progress Bar
    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
        "IQUBIX.Horizontal.TProgressbar",
        troughcolor=BUTTON,
        background=CYAN
    )

    progress = ttk.Progressbar(
        root,
        length=600,
        maximum=100,
        style="IQUBIX.Horizontal.TProgressbar"
    )
    progress.pack(pady=8)

    # Timer
    timer_label = tk.Label(
        root,
        text="Time: 15",
        font=("Arial", 16, "bold"),
        bg=NAVY,
        fg=YELLOW
    )
    timer_label.pack(pady=5)

    # Question
    question_label = tk.Label(
        root,
        text="",
        font=("Arial", 18, "bold"),
        bg=NAVY,
        fg=WHITE,
        wraplength=750
    )
    question_label.pack(pady=15)

    # Feedback
    feedback_label = tk.Label(
        root,
        text="",
        font=("Arial", 15, "bold"),
        bg=NAVY
    )
    feedback_label.pack(pady=5)

    # Answer Buttons
    answer_buttons = []

    def cancel_timer():
        nonlocal timer_id

        if timer_id is not None:
            root.after_cancel(timer_id)
            timer_id = None

    def show_question():
        nonlocal time_left, answered

        cancel_timer()

        answered = False
        time_left = 15

        question = questions_list[current_question]

        question_number.config(
            text=f"Question {current_question + 1} / {len(questions_list)}"
        )

        question_label.config(
            text=question["question"]
        )

        progress["value"] = (
            (current_question + 1) / len(questions_list)
        ) * 100

        feedback_label.config(text="")

        for i, button in enumerate(answer_buttons):
            button.config(
                text=question["options"][i],
                state="normal",
                bg=BUTTON,
                fg=WHITE
            )

        update_timer()

    def check_answer(selected):
        nonlocal score, answered

        if answered:
            return

        answered = True
        cancel_timer()

        correct_answer = questions_list[current_question]["answer"]

        if selected is None:
            feedback_label.config(
                text="Time's Up!",
                fg=RED
            )
        else:
            old_score = score

            score = calculate_score(
                score,
                selected,
                correct_answer
            )

            if score > old_score:
                feedback_label.config(
                    text="Correct Answer!",
                    fg=GREEN
                )
            else:
                feedback_label.config(
                    text="Wrong Answer!",
                    fg=RED
                )

        for button in answer_buttons:
            if button["text"] == correct_answer:
                button.config(bg=GREEN)

            elif button["text"] == selected:
                button.config(bg=RED)

            button.config(state="disabled")

        root.after(1200, next_question)

    def update_timer():
        nonlocal time_left, timer_id

        timer_label.config(
            text=f"Time: {time_left}"
        )

        if time_left > 0:
            time_left -= 1
            timer_id = root.after(1000, update_timer)
        else:
            timer_id = None
            check_answer(None)

    def next_question():
        nonlocal current_question

        current_question += 1

        if current_question < len(questions_list):
            show_question()
        else:
            show_result()

    def restart_quiz():
        cancel_timer()

        show_quiz(
            root,
            player_name,
            category,
            questions_list,
            on_finish
        )

    def finish_quiz():
        cancel_timer()

        if on_finish is not None:
            on_finish(
                player_name,
                category,
                score,
                len(questions_list)
            )

    def show_result():
        cancel_timer()

        show_results(
            root,
            player_name,
            category,
            score,
            len(questions_list),
            finish_quiz
        )

        # Add Restart Button
        tk.Button(
            root,
            text="Restart Quiz",
            font=("Arial", 14, "bold"),
            bg=CYAN,
            fg=NAVY,
            width=18,
            command=restart_quiz
        ).pack(pady=8)

    # Create Four Answer Buttons
    for i in range(4):
        button = tk.Button(
            root,
            text="",
            font=("Arial", 14, "bold"),
            bg=BUTTON,
            fg=WHITE,
            width=45,
            height=2,
            cursor="hand2",
            command=lambda i=i: check_answer(
                answer_buttons[i]["text"]
            )
        )

        button.pack(pady=5)
        answer_buttons.append(button)

    # Start Quiz
    if questions_list:
        show_question()