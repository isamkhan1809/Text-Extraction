import os
import uuid
import json
import tempfile
import requests
from bs4 import BeautifulSoup
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from text_extractor import EXTRACTORS, clean_text_content, text_splitter

app = FastAPI(title="TextExtract")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory result store keyed by job_id
_results: dict[str, list] = {}


def _scrape_url(url: str) -> list[dict]:
    resp = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "header", "footer", "nav",
                     "aside", "figure", "figcaption", "noscript", "iframe"]):
        tag.decompose()
    text = soup.get_text(separator="\n", strip=True)
    clean = clean_text_content(text)
    if not clean:
        return []
    return [{"text": c, "source": url, "type": "url"}
            for c in text_splitter.split_text(clean)]


def _process_file(path: str, filename: str) -> list[dict]:
    ext = os.path.splitext(filename)[1].lower()
    if ext not in EXTRACTORS:
        raise ValueError(f"Unsupported file type: {ext}")
    raw = EXTRACTORS[ext](path)
    clean = clean_text_content(raw)
    if not clean:
        return []
    return [{"text": c, "source": filename, "type": "file"}
            for c in text_splitter.split_text(clean)]


@app.post("/extract")
async def extract(
    files: List[UploadFile] = File(default=[]),
    urls: str = Form(default=""),
):
    records: list[dict] = []
    errors: list[str] = []

    with tempfile.TemporaryDirectory() as tmpdir:
        for upload in files:
            if not upload.filename:
                continue
            tmp_path = os.path.join(tmpdir, upload.filename)
            try:
                content = await upload.read()
                with open(tmp_path, "wb") as f:
                    f.write(content)
                records.extend(_process_file(tmp_path, upload.filename))
            except Exception as e:
                errors.append(f"{upload.filename}: {e}")

    url_list = [u.strip() for u in urls.splitlines() if u.strip()]
    for url in url_list:
        try:
            records.extend(_scrape_url(url))
        except Exception as e:
            errors.append(f"{url}: {e}")

    job_id = str(uuid.uuid4())
    _results[job_id] = records

    return {
        "job_id": job_id,
        "total_chunks": len(records),
        "total_sources": len(files) + len(url_list),
        "preview": records[:5],
        "errors": errors,
    }


@app.get("/download/{job_id}")
def download(job_id: str):
    if job_id not in _results:
        return JSONResponse({"error": "Job not found"}, status_code=404)
    tmp = tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", delete=False, encoding="utf-8"
    )
    json.dump(_results[job_id], tmp, ensure_ascii=False, indent=2)
    tmp.close()
    return FileResponse(tmp.name, media_type="application/json",
                        filename="training_data.json")


DIST = "frontend/dist"

app.mount("/assets", StaticFiles(directory=f"{DIST}/assets"), name="assets")


@app.get("/")
@app.get("/{full_path:path}")
def serve_react(full_path: str = ""):
    index = f"{DIST}/index.html"
    if not os.path.exists(index):
        return JSONResponse(
            {"error": "Frontend not built. Run: cd frontend && npm run build"},
            status_code=503,
        )
    return FileResponse(index)
