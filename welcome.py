import tkinter as tk
from PIL import Image, ImageTk


def show_welcome(root, on_start):
    for widget in root.winfo_children():
        widget.destroy()

    img = Image.open("background.png").resize((900, 600), Image.Resampling.LANCZOS)
    rgb_img = img.convert("RGB")
    background = ImageTk.PhotoImage(img)

    canvas = tk.Canvas(
        root,
        width=900,
        height=600,
        highlightthickness=0,
        bd=0,
    )
    canvas.place(x=0, y=0)
    canvas.create_image(0, 0, anchor="nw", image=background)
    canvas.image = background

    # أخذ لون الخلفية من داخل الشريط بعد الأيقونة
    r, g, b = rgb_img.getpixel((520, 382))
    box_bg = f"#{r:02x}{g:02x}{b:02x}"

    player_name = ""
    is_typing = False

    # غطاء يغطي جملة Enter your player name... عند بدء الكتابة
    cover_rect = canvas.create_rectangle(
        280,
        362,
        665,
        402,
        fill=box_bg,
        outline="",
        state="hidden",
    )

    name_text_id = canvas.create_text(
        295,
        382,
        text="",
        font=("Arial", 14, "bold"),
        fill="white",
        anchor="w",
    )

    # منطقة ضغط تغطي الشريط بالكامل من بعد الأيقونة لآخر المستطيل
    entry_area = canvas.create_rectangle(
        270,
        358,
        685,
        406,
        outline="",
        fill="",
    )

    def update_display():
        if is_typing:
            canvas.itemconfig(name_text_id, text=player_name + "|")
        else:
            canvas.itemconfig(name_text_id, text=player_name)

    def activate_typing(event=None):
        nonlocal is_typing
        is_typing = True
        canvas.itemconfig(cover_rect, state="normal")
        canvas.tag_raise(cover_rect)
        canvas.tag_raise(name_text_id)
        root.focus_set()
        update_display()

    def on_key_press(event):
        nonlocal player_name
        if not is_typing:
            return

        if event.keysym == "BackSpace":
            player_name = player_name[:-1]
        elif event.keysym == "Return":
            handle_start()
            return
        elif event.char and event.char.isprintable() and len(player_name) < 25:
            player_name += event.char

        update_display()

    canvas.tag_bind(entry_area, "<Button-1>", activate_typing)
    canvas.tag_bind(entry_area, "<Enter>", lambda event: canvas.config(cursor="xterm"))
    canvas.tag_bind(entry_area, "<Leave>", lambda event: canvas.config(cursor=""))
    root.bind("<Key>", on_key_press)

    def handle_start(event=None):
        typed_name = player_name.strip()
        if typed_name == "":
            return
        on_start(typed_name)

    btn_area = canvas.create_rectangle(
        347,
        440,
        347 + 210,
        440 + 34,
        outline="",
        fill="",
    )

    canvas.tag_bind(btn_area, "<Button-1>", handle_start)
    canvas.tag_bind(btn_area, "<Enter>", lambda event: canvas.config(cursor="hand2"))
    canvas.tag_bind(btn_area, "<Leave>", lambda event: canvas.config(cursor=""))