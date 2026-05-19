# text_extractor.py
# Codified pipeline
# Can now be imported OR run directly from terminal


import os
import re
import json
import requests
from bs4 import BeautifulSoup
from langchain_text_splitters import RecursiveCharacterTextSplitter

# File format readers
from docx import Document
import pdfplumber
from pptx import Presentation
from openpyxl import load_workbook

# OCR fallback
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import argparse  # <-- Added for command-line use

# --- Text cleaner ---
def clean_text_content(text: str) -> str:
    text = text.replace("\u00AD", "").replace("\u200B", "")
    text = re.sub(r"\s*-\s*\n\s*", "", text)  # hyphen + newline
    text = re.sub(r"\s+", " ", text)
    return text.strip()

# --- Text splitter ---
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2096,
    chunk_overlap=0,
    separators=["\n\n", "\n", " ", ""],
    length_function=len
)

# --- File type extractors ---

# Text extractor for HTML
def extract_from_html(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "header", "footer", "nav"]):
        tag.decompose()
    return soup.get_text(separator="\n", strip=True)

# Text extractor for text files
def extract_from_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

# Text extractor for .md
def extract_from_md(file_path: str) -> str:
    return extract_from_txt(file_path)

# Text extractor for word
def extract_from_docx(file_path: str) -> str:
    doc = Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs if para.text.strip()])

# Text extractor PDF
def extract_from_pdf(file_path: str) -> str:
    text = []

    # Try text extraction with pdfplumber
    with pdfplumber.open(file_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)

    # Fallback to OCR if no text extracted
    if not text:
        print("No extractable text found in {file_path}, falling back to OCR...")
        try:
            pages = convert_from_path(file_path)
            for i, page in enumerate(pages, start=1):
                ocr_text = pytesseract.image_to_string(page, lang="eng")
                if ocr_text.strip():
                    text.append(ocr_text)
        except Exception as e:
            print("OCR failed on {file_path}: {e}")

    return "\n".join(text)

# Text extractor for powerpoint
def extract_from_pptx(file_path: str) -> str:
    prs = Presentation(file_path)
    text = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text.append(shape.text)
    return "\n".join(text)

# Text extractor for excel
def extract_from_xlsx(file_path: str) -> str:
    wb = load_workbook(file_path, data_only=True)
    text = []
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        for row in ws.iter_rows(values_only=True):
            row_text = " ".join([str(cell) for cell in row if cell is not None])
            if row_text.strip():
                text.append(row_text)
    return "\n".join(text)

# --- Dispatcher for file extensions ---
EXTRACTORS = {
    ".html": extract_from_html,
    ".htm": extract_from_html,
    ".txt": extract_from_txt,
    ".md": extract_from_md,
    ".docx": extract_from_docx,
    ".pdf": extract_from_pdf,
    ".pptx": extract_from_pptx,
    ".xlsx": extract_from_xlsx,
}

# Method does all the text extraction and checks if the file or url exists to perform text extraction
def generate_domain_training_data(sources: list, output_file_path: str):
    """
    Processes a list of sources (URLs or local folders with mixed files),
    extracts text, cleans, chunks, and saves as JSON array.
    """
    all_records = []

    for source, domain_name in sources:
        if source.startswith("http://") or source.startswith("https://"):
            # URL fetch
            try:
                resp = requests.get(source, timeout=15)
                resp.raise_for_status()
                html = resp.text
            except Exception as e:
                print(f"Failed to fetch URL {source}: {e}")
                continue

            soup = BeautifulSoup(html, "html.parser")
            
             # Removes non-content tags like the header, footer and nav
            for tag in soup(["script", "style", "header", "footer", "nav"]):
                tag.decompose()
            text = soup.get_text(separator="\n", strip=True)
            clean_text = clean_text_content(text)
            if not clean_text:
                continue
            chunks = text_splitter.split_text(clean_text)
            for c in chunks:
                all_records.append({"text": c, "source": domain_name, "url": source})

        else:
            # Local folder or file
            folder_path = source
            if not os.path.exists(folder_path):
                print(f"Local folder {folder_path} does not exist, skipping.")
                continue

            if os.path.isfile(folder_path):
                files = [os.path.basename(folder_path)]
                root = os.path.dirname(folder_path)
            else:
                files = []
                for r, _, f in os.walk(folder_path):
                    root = r
                    files.extend(f)

            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext not in EXTRACTORS:
                    continue
                file_path = os.path.join(root, file)
                try:
                    raw_text = EXTRACTORS[ext](file_path)
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")
                    continue
                clean_text = clean_text_content(raw_text)
                if not clean_text:
                    continue
                chunks = text_splitter.split_text(clean_text)
                for c in chunks:
                    all_records.append({
                        "text": c,
                        "source": domain_name,
                        "file": file_path
                    })

    # Save JSON
    with open(output_file_path, "w", encoding="utf-8") as out_f:
        json.dump(all_records, out_f, ensure_ascii=False, indent=4)

    print("All sources processed. JSON output saved as {output_file_path}")