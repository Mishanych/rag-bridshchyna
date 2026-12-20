from src.chunking import clean_page


def build_corpus(reader) -> tuple[str, list[tuple[int, int | None]]]:
    parts = []              # cleaned texts of pages
    page_starts = []        # (offset, printed_page)
    offset = 0              # length of everything accumulated so far

    for pdf_page in reader.pages:
        printed_page, text = clean_page(pdf_page.extract_text())
        if not text:                       # skip empty pages
            continue

        page_starts.append((offset, printed_page))
        parts.append(text)
        offset += len(text) + 1            # +1 for the space separator

    full_text = " ".join(parts)
    return full_text, page_starts