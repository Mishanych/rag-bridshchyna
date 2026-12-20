import re

URL_LINE = "https://www.brodyhistory.org.ua/"
FOOTNOTE = re.compile(r"^\d{1,3}[^\W\d_]")  # 1-3 digits immediately followed by a letter


def clean_page(raw: str) -> tuple[int | None, str]:
    """Clean raw text of a single PDF page.

    Returns (printed_page_number, cleaned_text). The page number is None
    if the first line is not purely numeric.
    """
    # 1. Split into lines and strip surrounding whitespace
    lines = [line.strip() for line in raw.splitlines()]

    # 2. Page number: the first line, if it consists only of digits
    printed_page = None
    if lines and lines[0].isdigit():
        printed_page = int(lines[0])
        lines = lines[1:]

    # 3. Drop noise lines: empty, header URL, footnotes
    lines = [
        line for line in lines
        if line                          # not empty
        and line != URL_LINE             # not the running header
        and not FOOTNOTE.match(line)     # not a footnote
    ]

    # 4. Join lines and remove hyphenation (hyphen + newline before a lowercase letter)
    text = "\n".join(lines)
    text = re.sub(r"-\n(?=[а-яіїєґa-z])", "", text)

    # 5. Collapse remaining newlines and repeated whitespace into single spaces
    text = re.sub(r"\s+", " ", text).strip()

    return printed_page, text

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be in [0, chunk_size)")

    step = chunk_size - overlap
    chunks = []

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)

        if start + chunk_size >= len(text):
            break

    return chunks