# d2r-line-annotator

A simple GUI tool for annotating line images from Diablo 2 Resurrected tooltips.

Each image is displayed, and you type the corresponding text into an input box.  
Annotations are saved to a CSV file and progress is automatically preserved.

---

## **Features**

- Image-based annotation with a simple GUI  
- Press **Enter** to save and move to the next image  
- Automatically skips already annotated images  
- Progress is saved instantly to CSV  
- Displays current progress and filename  

---

## **Setup**

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd d2r-line-annotator
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

## 3. Install dependencies
```bash
pip install -r requirements.txt
```

## **Running**

### Run the Annotation Script
You must pass the image folder and CSV path as command-line arguments:
```bash
python run.py --images "C:\path\to\line_images" --csv "C:\path\to\annotations\line_annotations.csv"
```
