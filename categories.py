import tkinter as tk
from PIL import Image, ImageTk


def show_categories(root, player_name, on_category_selected):

    # Clear Previous Screen
    for widget in root.winfo_children():
        widget.destroy()

    # Load Background Image
    image = Image.open("categories_bg.png")
    image = image.resize((900, 600))

    background = ImageTk.PhotoImage(image)

    # Create Canvas
    canvas = tk.Canvas(
        root,
        width=900,
        height=600,
        highlightthickness=0
    )

    canvas.pack(fill="both", expand=True)

    # Display Background
    canvas.create_image(
        0, 0,
        image=background,
        anchor="nw"
    )

    canvas.background = background

    # Category Buttons Areas
    buttons = [
        (100, 455, 240, 495, "Python"),
        (380, 455, 520, 495, "Technology"),
        (665, 455, 810, 495, "General Knowledge")
    ]

    # Select Category
    def select_category(category):

        on_category_selected(category)

    # Mouse Click
    def on_click(event):

        x = event.x
        y = event.y

        for x1, y1, x2, y2, name in buttons:

            if x1 <= x <= x2 and y1 <= y <= y2:

                select_category(name)

    # Mouse Hover
    def on_motion(event):

        hovering = any(
            x1 <= event.x <= x2 and y1 <= event.y <= y2
            for x1, y1, x2, y2, name in buttons
        )

        canvas.configure(
            cursor="hand2" if hovering else ""
        )

    # Bind Events
    canvas.bind("<Button-1>", on_click)
    canvas.bind("<Motion>", on_motion)