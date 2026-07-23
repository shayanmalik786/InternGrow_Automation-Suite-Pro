import os
import zipfile
from pathlib import Path

# ===== OPTIONAL LIBRARIES =====
try:
    from docx import Document
except:
    Document = None

try:
    from openpyxl import Workbook
except:
    Workbook = None

try:
    from PIL import Image, ImageDraw
except:
    Image = None

try:
    from reportlab.platypus import SimpleDocTemplate, Paragraph
    from reportlab.lib.styles import getSampleStyleSheet
except:
    SimpleDocTemplate = None

# ==============================
# CHANGE THIS PATH IF NEEDED
# ==============================
desktop = r"C:\Users\Shayan\OneDrive\Desktop"

folder = os.path.join(desktop, "Test_Folder")
os.makedirs(folder, exist_ok=True)

# ==============================
# TEXT FILES
# ==============================

files = {
    "Notes.txt": "Automation Suite Pro Demo Notes\nTesting File Organizer.",
    "readme.md": "# Automation Suite Pro\nDemo README",
    "data.csv": "ID,Name\n1,Alice\n2,Bob\n3,Charlie",
    "test.py": 'print("Automation Suite Pro")',
    "script.js": 'console.log("Hello World");',
    "index.html": "<html><body><h1>Automation Suite Pro</h1></body></html>",
    "sample_text.txt": """
Name: John Smith
Email: johnsmith@gmail.com
support@company.com

Phone:
+92 300 1234567
0312-9876543

Website:
https://python.org

IP:
192.168.1.10
8.8.8.8
"""
}

for filename, content in files.items():
    with open(os.path.join(folder, filename), "w", encoding="utf-8") as f:
        f.write(content)

# ==============================
# DOCX
# ==============================

if Document:
    doc = Document()
    doc.add_heading("Project Report", 0)
    doc.add_paragraph("Automation Suite Pro Test Report")
    doc.save(os.path.join(folder, "Project_Report.docx"))
else:
    open(os.path.join(folder, "Project_Report.docx"), "wb").close()

# ==============================
# XLSX
# ==============================

if Workbook:
    wb = Workbook()
    ws = wb.active
    ws.append(["Item", "Qty"])
    ws.append(["Motor", 6])
    ws.append(["Sensor", 4])
    wb.save(os.path.join(folder, "Invoice.xlsx"))
else:
    open(os.path.join(folder, "Invoice.xlsx"), "wb").close()

# ==============================
# PDF
# ==============================

if SimpleDocTemplate:
    pdf = SimpleDocTemplate(os.path.join(folder, "Resume.pdf"))
    styles = getSampleStyleSheet()
    pdf.build([
        Paragraph("John Smith", styles["Heading1"]),
        Paragraph("Automation Suite Pro Demo Resume", styles["Normal"])
    ])
else:
    open(os.path.join(folder, "Resume.pdf"), "wb").close()

# ==============================
# IMAGES
# ==============================

if Image:
    img = Image.new("RGB", (800, 500), color=(0, 120, 255))
    d = ImageDraw.Draw(img)
    d.text((40, 40), "Automation Suite Pro", fill="white")

    img.save(os.path.join(folder, "photo1.jpg"))
    img.save(os.path.join(folder, "logo.png"))
    img.save(os.path.join(folder, "wallpaper.jpeg"))
else:
    open(os.path.join(folder, "photo1.jpg"), "wb").close()
    open(os.path.join(folder, "logo.png"), "wb").close()
    open(os.path.join(folder, "wallpaper.jpeg"), "wb").close()

# ==============================
# PLACEHOLDER FILES
# ==============================

for file in [
    "Presentation.pptx",
    "demo.mp4",
    "music.mp3"
]:
    with open(os.path.join(folder, file), "wb") as f:
        f.write(b"Demo Placeholder")

# ==============================
# BACKUP ZIP
# ==============================

backup = os.path.join(folder, "backup.zip")

with zipfile.ZipFile(backup, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("backup.txt", "Backup File")

# ==============================
# FINAL ZIP
# ==============================

zip_path = os.path.join(desktop, "Test_Folder.zip")

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(folder):
        for file in files:
            filepath = os.path.join(root, file)
            arcname = os.path.relpath(filepath, desktop)
            zipf.write(filepath, arcname)

print("=" * 60)
print("✅ Test Folder Created Successfully!")
print("📁 Folder :", folder)
print("📦 ZIP    :", zip_path)
print("=" * 60)