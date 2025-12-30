import customtkinter as ctk
import subprocess
import sys
from PIL import Image, ImageTk  # For logo

# ---------- Settings ----------
ctk.set_appearance_mode("light")   # Default theme
ctk.set_default_color_theme("blue")

APP_WIDTH = 180
APP_HEIGHT = 80

# ---------- Functions ----------
def open_app(script):
    subprocess.Popen([sys.executable, script])

def change_theme(choice):
    ctk.set_appearance_mode(choice.lower())

# ---------- Main Window ----------
root = ctk.CTk()
root.title("Machine Learning App Launcher")
window_width = 800
window_height = 500

# Center the window on the screen
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)

# ---------- Grid Configuration ----------
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)  # Center canvas expands

# ---------- Sidebar ----------
sidebar = ctk.CTkFrame(root, width=200, fg_color="#d3d3d3")
sidebar.grid(row=0, column=0, sticky="ns")

# --- Logo at the top ---
try:
    logo_image = Image.open("logo.png")  # Replace with your logo path
    logo_image = logo_image.resize((120, 120))  # Adjust size as needed
    logo_photo = ImageTk.PhotoImage(logo_image)
    logo_label = ctk.CTkLabel(sidebar, image=logo_photo, text="")
    logo_label.pack(pady=(20, 20))
except Exception:
    logo_label = ctk.CTkLabel(sidebar, text="LOGO", font=ctk.CTkFont(size=20, weight="bold"))
    logo_label.pack(pady=(20, 20))

# --- Sidebar Buttons / Navigation ---
apps_sidebar = [
    ("Application", None),
    ("Forum", None)
]

for name, script in apps_sidebar:
    btn = ctk.CTkButton(
        sidebar,
        text=name,
        fg_color="#bbbbbb",
        hover_color="#aaaaaa",
        corner_radius=10,
        text_color="#000000"  # Black text
    )
    btn.pack(pady=5, padx=10, fill="x")

# ---------- Theme Controls at Bottom ----------
theme_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
theme_frame.pack(side="bottom", pady=20, fill="x")

theme_label = ctk.CTkLabel(theme_frame, text="Theme", font=ctk.CTkFont(size=14), text_color="#000000")
theme_label.pack(pady=(0, 5))

theme_dropdown = ctk.CTkOptionMenu(theme_frame, values=["Light", "Dark"], command=change_theme)
theme_dropdown.set("Light")
theme_dropdown.pack(pady=(0, 0), padx=10, fill="x")

# ---------- Center Canvas ----------
center_frame = ctk.CTkFrame(root, fg_color="transparent")
center_frame.grid(row=0, column=1, sticky="nsew")

# Canvas frame to center content
canvas_frame = ctk.CTkFrame(center_frame, fg_color="transparent")
canvas_frame.place(relx=0.5, rely=0.5, anchor="center")  # CENTERED

title = ctk.CTkLabel(canvas_frame, text="Machine Learning Applications", font=ctk.CTkFont(size=20, weight="bold"))
title.pack(pady=20)

grid = ctk.CTkFrame(canvas_frame, fg_color="transparent")
grid.pack()

# App Buttons
apps = [
    ("Object Recognition", "object_recognition.py"),
    ("Face Recognition", "face_recognition.py"),
    ("Object Detection", "object_detection.py"),
    ("Face Detection", "face_detection.py"),
    ("QR/Barcode Reader", "barcode_reader.py")
]

row = col = 0
for name, script in apps:
    btn = ctk.CTkButton(
        grid,
        text=name,
        width=APP_WIDTH,
        height=APP_HEIGHT,
        corner_radius=20,
        font=ctk.CTkFont(size=13, weight="bold"),
        command=lambda s=script: open_app(s)
    )
    btn.grid(row=row, column=col, padx=15, pady=15)

    col += 1
    if col == 2:
        col = 0
        row += 1

# ---------- Run ----------
root.mainloop()
