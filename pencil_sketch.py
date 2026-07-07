import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk


# ==============================
# Pencil Sketch Function
# ==============================
def pencil_sketch_steps(path):
    image = cv2.imread(path)

    if image is None:
        messagebox.showerror("Error", "Unable to open image.")
        return None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    inv_gray = 255 - gray
    blur_img = cv2.GaussianBlur(inv_gray, (101, 101), 0)
    inv_blur = 255 - blur_img
    sketch = cv2.divide(gray, inv_blur, scale=255.0)

    return image, gray, inv_gray, blur_img, inv_blur, sketch


# ==============================
# Browse Image
# ==============================
def browse_image():

    file_path = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png *.bmp")
        ]
    )

    if not file_path:
        return

    global original_img_cv
    global sketch_img_cv

    result = pencil_sketch_steps(file_path)

    if result is None:
        return

    img, gray, inv_gray, blur_img, inv_blur, sketch = result

    original_img_cv = img
    sketch_img_cv = sketch

    # Remove previous images
    for widget in content_frame.winfo_children():
        if isinstance(widget, Label) and hasattr(widget, "image"):
            widget.destroy()

    images = [
        ("Original Image", cv2.cvtColor(img, cv2.COLOR_BGR2RGB)),
        ("Gray Image", gray),
        ("Inverted Gray", inv_gray),
        ("Blurred Inverted", blur_img),
        ("Inverted Blur", inv_blur),
        ("Final Sketch", sketch),
    ]

    x = 600
    y = 40
    gap = 240

    for i, (title, image) in enumerate(images):

        resized = cv2.resize(image, (300, 160))

        if len(resized.shape) == 2:
            img_pil = Image.fromarray(resized)
        else:
            img_pil = Image.fromarray(resized)

        img_tk = ImageTk.PhotoImage(img_pil)

        img_label = Label(
            content_frame,
            image=img_tk,
            bd=3,
            relief=RIDGE
        )

        img_label.image = img_tk

        img_label.place(
            x=x,
            y=y + (gap * i)
        )

        text = Label(
            content_frame,
            text=title,
            font=("Arial", 12, "bold"),
            bg="white"
        )

        text.place(
            x=x + 90,
            y=y + (gap * i) + 165
        )

    save_btn.config(state=NORMAL)
    # ==============================
# Save Sketch
# ==============================
def save_sketch():

    if sketch_img_cv is None:
        messagebox.showerror("Error", "No sketch to save.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[
            ("JPEG Image", "*.jpg"),
            ("PNG Image", "*.png"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        cv2.imwrite(file_path, sketch_img_cv)
        messagebox.showinfo("Success", "Sketch saved successfully!")


# ==============================
# Main Window
# ==============================
root = Tk()
root.title("Edge Preserving Pencil Sketch Generation Using OpenCV")
root.geometry("1366x768")
root.resizable(False, False)


# ==============================
# Scrollable Canvas
# ==============================
main_frame = Frame(root)
main_frame.pack(fill=BOTH, expand=True)

canvas = Canvas(main_frame, bg="lightblue")

scrollbar = Scrollbar(
    main_frame,
    orient=VERTICAL,
    command=canvas.yview
)

scrollable_frame = Frame(
    canvas,
    bg="lightblue",
    width=1340,
    height=1700
)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar.pack(side=RIGHT, fill=Y)

content_frame = scrollable_frame


# ==============================
# Title
# ==============================
title = Label(
    content_frame,
    text="Edge Preserving Pencil Sketch Generation Using OpenCV",
    font=("Georgia", 24, "bold"),
    bg="lightblue",
    fg="#222"
)

title.place(x=170, y=20)


# ==============================
# Buttons
# ==============================
browse_btn = Button(
    content_frame,
    text="Browse Image",
    font=("Arial", 14, "bold"),
    bg="#2c7be5",
    fg="white",
    width=16,
    command=browse_image
)

browse_btn.place(x=50, y=90)

save_btn = Button(
    content_frame,
    text="Save Sketch",
    font=("Arial", 14, "bold"),
    bg="#28a745",
    fg="white",
    width=16,
    state=DISABLED,
    command=save_sketch
)

save_btn.place(x=50, y=150)
# ==============================
# Instructions
# ==============================
instruction_title = Label(
    content_frame,
    text="How to Use",
    font=("Helvetica", 16, "bold"),
    bg="lightblue",
    fg="black"
)

instruction_title.place(x=50, y=240)

steps = [
    "1. Click 'Browse Image' and select a photo.",
    "2. The application converts the image into a pencil sketch.",
    "3. View all six image processing steps.",
    "4. Scroll down to see all generated images.",
    "5. Click 'Save Sketch' to save the final result."
]

for i, step in enumerate(steps):
    Label(
        content_frame,
        text=step,
        font=("Arial", 12),
        bg="lightblue",
        anchor="w"
    ).place(x=50, y=280 + (i * 30))


# ==============================
# Global Variables
# ==============================
original_img_cv = None
sketch_img_cv = None


# ==============================
# Start Application
# ==============================
root.mainloop()
# ========= Scrollable Canvas =========
