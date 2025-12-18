import PyPDF2
from typing import List
from pathlib import Path
import re
from src.llmcore.ingestion.ingestion import file_, file_path


def chunker(file_path: Path, file_name: str) -> List:
    reader = PyPDF2.PdfReader(file_path / file_name)
    chunks = []
    n_pages = len(reader.pages)
    for i in range(n_pages):
        page = reader.pages[i]
        content = page.extract_text()
        content = re.sub(r"\[.*?\]", " ", content)
        content = re.sub(r"[\t \n]", " ", content)
        chunks.append(content)
    return chunks
