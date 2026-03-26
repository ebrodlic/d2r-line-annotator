# d2r-line-annotator

A small Python tool to annotate line images from Diablo 2 Resurrected tooltips.  
Each line image is displayed via the terminal, and you type the text for it.  
Annotations are saved to a CSV file.

---

## **Setup**

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd d2r-line-annotator
```

### 2. Create and activate a virtual environment
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python -m venv venv
source venv/bin/activate

## 3. Install dependencies
pip install -r requirements.txt

## 4. Run the Annotation Script
# You must pass the image folder and CSV path as command-line arguments:
```bash
python annotate_lines.py --images "C:\path\to\line_images" --csv "C:\path\to\annotations\line_annotations.csv"
```
