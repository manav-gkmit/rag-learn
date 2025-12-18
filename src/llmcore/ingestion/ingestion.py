from pathlib import Path
import requests

file_path = Path() / "data"
file_ = "data.pdf"
path = file_path.mkdir(parents=True, exist_ok=True)

url = "https://arxiv.org/pdf/2005.11401"

with requests.get(url, stream=True) as r:
    r.raise_for_status()
    with open(file_path / file_, "wb") as f:
        for chunk in r.iter_content(chunk_size=512):
            f.write(chunk)
