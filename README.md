# Text Extraction Pipeline

A modular and extensible pipeline for extracting, cleaning, and chunking text from both web content and local documents. Designed for NLP preprocessing, dataset creation, and general data-ingestion workflows.

## Features

- **Multi-source ingestion**: Extract text from URLs or local files
- **Multi-format support**: PDF, DOCX, PPTX, XLSX, TXT, MD, HTML
- **Text normalization**: Cleaning, deduplication, and formatting
- **Chunking engine**: Splits long documents into structured segments
- **JSON export**: Saves processed content for downstream ML pipelines
- **Modular architecture**: Run as a standalone script or import as a Python module

## Performing the text extraction

- Ensure you have provided the path to any files to perform text extration on in the test.py file and if you want to process a URL make sure to provide a link in the test.py file e.g. "https://dfsaen.thomsonreuters.com/entiresection/1"

## Supported File Types
- PDF (with OCR fallback using Tesseract)
- DOCX
- PPTX
- XLSX
- TXT
- MD
- HTML / HTM


## Project Structure
```
text-extraction/
├── domain_data_pipeline.py # Core extraction/cleaning/chunking pipeline
├── test.py # Example script for running the pipeline locally
├── input/ # Place source documents here
├── output/ # JSON output files
└── requirements.txt # Dependencies
```

## Prerequisites

- Python 3.x
- Playwright

Optional (for OCR extraction):

- **Tesseract OCR**
- **Poppler**

macOS installation example:

```bash
brew install tesseract
brew install poppler


## Setup

### 1. Create and activate a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate

### 2. Install dependencies
```bash
pip install playwright
python -m playwright install
pip install scrapegraph-py
pip install boto3 beautifulsoup4 requests python-dotenv pyyaml tqdm selenium
pip install -r requirements.txt

### 3. Runing the code
```bash
python3 test.py








