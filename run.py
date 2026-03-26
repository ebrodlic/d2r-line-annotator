import cv2
import os
import csv
import argparse

# --- Parse command-line arguments ---
parser = argparse.ArgumentParser(description="Annotate line images from D2R tooltips")
parser.add_argument("--images", required=True, help="Folder containing line images")
parser.add_argument("--csv", required=True, help="CSV file to store annotations")
args = parser.parse_args()

image_folder = args.images
csv_file = args.csv

# --- Check folders exist ---
if not os.path.exists(image_folder):
    raise ValueError(f"Image folder does not exist: {image_folder}")

# Create parent folder for CSV if it doesn't exist
os.makedirs(os.path.dirname(csv_file), exist_ok=True)

# --- Load already annotated images to resume ---
annotated = set()
if os.path.exists(csv_file):
    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if row:
                annotated.add(row[0])

# --- Open CSV for appending ---
with open(csv_file, 'a', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    
    # Get all images sorted
    images = sorted([fn for fn in os.listdir(image_folder) if fn.lower().endswith(('.png', '.jpg', '.bmp'))])

    for img_name in images:
        if img_name in annotated:
            continue  # skip already annotated

        img_path = os.path.join(image_folder, img_name)
        img = cv2.imread(img_path)
        if img is None:
            print(f"Warning: Failed to load {img_path}, skipping.")
            continue

        cv2.imshow('Line Image', img)
        cv2.waitKey(1)  # Needed to render the image

        # --- Input annotation ---
        text = input(f"Enter text for {img_name}: ").strip()

        # --- Save to CSV ---
        writer.writerow([img_name, text])
        f.flush()  # ensure it is written

        cv2.destroyAllWindows()