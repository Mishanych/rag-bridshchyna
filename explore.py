import pypdf

from src.chunking import chunk_spans, page_for_offset
from src.corpus import build_corpus

file_path = "data/Zbirnyk Bridshchyna-kraj_#15_2024_site..pdf"

with pypdf.PdfReader(file_path) as reader:
    full_text, page_starts = build_corpus(reader)

spans = chunk_spans(full_text, 1000, 200)
print("chars:", len(full_text), "chunks:", len(spans))

for start, chunk in (spans[0], spans[len(spans) // 2], spans[-1]):
    print(page_for_offset(page_starts, start), "|", chunk[:300])