import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import csv
import argparse

# ----------------- Parse CLI arguments -----------------
parser = argparse.ArgumentParser(description="Annotate line images from D2R tooltips")
parser.add_argument("--images", required=True, help="Folder containing line images")
parser.add_argument("--csv", required=True, help="CSV file to store annotations")
args = parser.parse_args()

IMAGE_FOLDER = args.images
CSV_FILE = args.csv

# Create parent folder for CSV if it doesn't exist
os.makedirs(os.path.dirname(CSV_FILE), exist_ok=True)

# ----------------- Load images -----------------
images = sorted([f for f in os.listdir(IMAGE_FOLDER) if f.lower().endswith(('.png', '.jpg', '.bmp'))])
annotations = {}
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if row:
                annotations[row[0]] = row[1]

# ----------------- GUI -----------------
class Annotator(tk.Tk):
    def __init__(self, images):
        super().__init__()
        self.title("D2R Line Image Annotator")
        self.images = images
        self.index = 0

        self.img_label = tk.Label(self)
        self.img_label.pack()

        self.entry = tk.Entry(self, width=50)
        self.entry.pack()
        self.entry.bind("<Return>", self.save_and_next)

        self.status = tk.Label(self, text="")
        self.status.pack()

        self.load_image()

    def load_image(self):
        if self.index >= len(self.images):
            messagebox.showinfo("Done", "All images annotated!")
            self.destroy()
            return

        img_name = self.images[self.index]
        if img_name in annotations:
            self.index += 1
            self.load_image()
            return

        img_path = os.path.join(IMAGE_FOLDER, img_name)
        pil_img = Image.open(img_path)
        tk_img = ImageTk.PhotoImage(pil_img)
        self.img_label.configure(image=tk_img)
        self.img_label.image = tk_img
        self.entry.delete(0, tk.END)
        self.status.config(text=f"{self.index+1}/{len(self.images)}: {img_name}")
        self.entry.focus()

    def save_and_next(self, event=None):
        text = self.entry.get().strip()
        img_name = self.images[self.index]
        if text:
            annotations[img_name] = text
            with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([img_name, text])
        self.index += 1
        self.load_image()

# ----------------- Run -----------------
app = Annotator(images)
app.mainloop()