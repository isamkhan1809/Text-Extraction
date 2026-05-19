# TextExtract — ML Training Data Builder

A web application that extracts clean text from PDFs, Word documents, and web URLs, then exports a structured JSON file ready for model training.

Strips headers, footers, images, navigation, and all non-content elements — leaving only the pure body text.

---

## Features

- **File upload** — drag & drop or browse for PDF, DOCX, PPTX, XLSX, TXT, MD, HTML
- **Web scraping** — paste one or more URLs, content is scraped and cleaned automatically
- **OCR fallback** — scanned PDFs with no extractable text are processed via Tesseract
- **JSON export** — download a structured `training_data.json` chunked and ready for fine-tuning
- **Live preview** — inspect the first 5 extracted chunks before downloading
- **Error reporting** — failed sources are reported without blocking the rest

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python · FastAPI · uvicorn |
| Extraction | pdfplumber · python-docx · BeautifulSoup · pytesseract |
| Text chunking | LangChain `RecursiveCharacterTextSplitter` |
| Frontend | React · Vite · CSS Modules |

---

## Project Structure

```
Text-Extraction/
├── app.py                  # FastAPI backend & API routes
├── text_extractor.py       # Core extraction pipeline
├── requirements.txt        # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── components/
│   │       ├── Header
│   │       ├── InputPanel
│   │       ├── DropZone
│   │       ├── FileList
│   │       ├── UrlInput
│   │       ├── ResultsPanel
│   │       ├── ChunkCard
│   │       └── Toast
│   └── vite.config.js
└── static/                 # Legacy vanilla HTML version
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Tesseract OCR (for scanned PDFs)

**macOS:**
```bash
brew install tesseract
brew install poppler
```

**Ubuntu/Debian:**
```bash
sudo apt install tesseract-ocr poppler-utils
```

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Install frontend dependencies

```bash
cd frontend
npm install
```

---

## Running the App

### Development (recommended)

Run the backend and frontend separately — Vite proxies API calls automatically.

```bash
# Terminal 1 — backend
uvicorn app:app --reload --port 8000

# Terminal 2 — frontend
cd frontend
npm run dev
```

Open **http://localhost:5173**

### Production

Build the React app once, then serve everything through FastAPI on a single port.

```bash
cd frontend && npm run build
cd ..
uvicorn app:app --port 8000
```

Open **http://localhost:8000**

---

## Output Format

Each extracted chunk is saved as a JSON object:

```json
[
  {
    "text": "The extracted body text content...",
    "source": "document.pdf",
    "type": "file"
  },
  {
    "text": "Scraped paragraph content...",
    "source": "https://example.com/page",
    "type": "url"
  }
]
```

---

## Supported File Types

| Format | Extension |
|---|---|
| PDF | `.pdf` |
| Word | `.docx` |
| PowerPoint | `.pptx` |
| Excel | `.xlsx` |
| Plain text | `.txt` |
| Markdown | `.md` |
| HTML | `.html` `.htm` |

---

## License

MIT
