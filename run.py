import os
import csv
import cv2

# Folder with your line images
image_folder = os.environ.get("LINE_IMAGES_DIRECTORY")
csv_file = os.environ.get("ANNOTATIONS_FILE")

# Check for env variables
if not image_folder or not csv_file:
    raise ValueError("Please set LINE_IMAGES and ANNOTATIONS environment variables.")

# Get all images sorted
images = sorted([f for f in os.listdir(image_folder) if f.endswith(('.png'))])

# Load already annotated images to resume
annotated = set()
if os.path.exists(csv_file):
    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            annotated.add(row[0])

# Open CSV for appending
with open(csv_file, 'a', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    
    for img_name in images:
        if img_name in annotated:
            continue  # skip already annotated
        
        img_path = os.path.join(image_folder, img_name)
        img = cv2.imread(img_path)
        cv2.imshow('Line Image', img)
        cv2.waitKey(1)  # needed to render the image
        
        # Input annotation
        text = input(f"Enter text for {img_name}: ")
        
        # Save to CSV
        writer.writerow([img_name, text])
        f.flush()  # ensure it's written
        
        cv2.destroyAllWindows()