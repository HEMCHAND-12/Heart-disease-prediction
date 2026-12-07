"""Export refreshed report to Word/PDF and the complete HTML slide deck to PDF."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from scripts.export_word import export

ROOT = Path(__file__).resolve().parents[1]


def markdown_html(text):
    import mistune
    renderer = mistune.create_markdown(escape=True, plugins=["table"])
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    style = "@page{size:A4 landscape;margin:14mm}body{font:10px Arial;color:#172b3a}table{border-collapse:collapse;width:100%;font-size:8px;table-layout:fixed}td,th{border:1px solid #aab9c4;padding:4px;overflow-wrap:anywhere}tr{break-inside:avoid}thead{display:table-header-group}pre,code{white-space:pre-wrap;overflow-wrap:anywhere}h1,h2,h3{break-after:avoid}img{max-width:100%}"
    return f'<!doctype html><html><head><meta charset="utf-8"><title>PaRSEL final report</title><style>{style}</style></head><body>{renderer(text)}</body></html>'


def print_pdf(chrome, source, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="parsel-chrome-") as profile:
        result = subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
                                 f"--user-data-dir={profile}", "--no-pdf-header-footer", f"--print-to-pdf={output.resolve()}", source.resolve().as_uri()],
                                capture_output=True, text=True, timeout=24, check=False)
        if result.returncode or not output.exists() or not output.read_bytes().startswith(b"%PDF-"):
            raise RuntimeError(f"PDF export failed: {result.stderr[-2000:]}")


def build(root=ROOT):
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        raise RuntimeError("PDF export requires a local Chrome/Chromium executable")
    destination = root / "docs" / "export"
    destination.mkdir(parents=True, exist_ok=True)
    report = root / "docs" / "final_report.md"
    html = destination / "final_report.html"
    html.write_text(markdown_html(report.read_text()))
    word = export(report, destination / "final_report.docx")
    pdf = destination / "final_report.pdf"
    print_pdf(chrome, html, pdf)
    slides = root / "presentation_pack" / "slides" / "presentation.html"
    slide_pdf = slides.with_suffix(".pdf")
    print_pdf(chrome, slides, slide_pdf)
    for path in (pdf, word):
        shutil.copyfile(path, root / "presentation_pack" / "report" / path.name)
    files = [report, html, word, pdf, slides, slide_pdf, root / "docs" / "generated" / "paper_comparison.json"]
    manifest = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    (destination / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("Exported Word, report PDF and all slide pages; manifest: docs/export/manifest.json")
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    build()
