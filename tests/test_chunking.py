from src.chunking import clean_page, chunk_text, chunk_spans, page_for_offset
import pytest

def test_page_number_extracted():
    page, text = clean_page("39\nтекст")
    assert page == 39
    assert text == "текст"

def test_header_url_removed():
    page, text = clean_page("39\nтекст\nhttps://www.brodyhistory.org.ua/")
    assert "brodyhistory" not in text

def test_hyphenation_joined():
    page, text = clean_page("39\nтекст\nhttps://www.brodyhistory.org.ua/\nЗаболот-\nці")
    assert "Заболотці" in text

def test_footnote_removed_but_year_kept():
    page, text = clean_page("39\nтекст\nhttps://www.brodyhistory.org.ua/\nЗаболот-\nці\n"
                            "17Fayerabend. Wanderungen… Bd. 2.\n1798 р.")
    assert "1798" in text
    assert "Fayerabend" not in text


def test_empty_text_gives_no_chunks():
    assert chunk_text("", 10, 2) == []
def test_short_text_is_single_chunk():
    assert chunk_text("text123tex", 10, 2) == ["text123tex"]

TEXT = "abcdefghij" * 50          # 500 символів
SIZE, OVERLAP = 100, 20

def test_chunks_not_longer_than_size():
    chunks = chunk_text(TEXT, SIZE, OVERLAP)
    assert all(len(c) <= SIZE for c in chunks)

def test_overlap_between_neighbours():
    chunks = chunk_text(TEXT, SIZE, OVERLAP)
    for current, following in zip(chunks, chunks[1:]):
        assert current[-OVERLAP:] == following[:OVERLAP]

def test_no_text_lost():
    chunks = chunk_text(TEXT, SIZE, OVERLAP)
    rebuilt = chunks[0] + "".join(c[OVERLAP:] for c in chunks[1:])
    assert rebuilt == TEXT

def test_overlap_not_smaller_than_size_raises():
    with pytest.raises(ValueError):
        chunk_text("abc", 10, 10)

def test_chunk_spans_positions():
    assert chunk_spans("abcdefghij", 4, 1) == [(0, "abcd"), (3, "defg"), (6, "ghij")]

def test_chunk_spans_offsets_match_text():
    text = "abcdefghij" * 50
    for start, chunk in chunk_spans(text, 100, 20):
        assert text[start:start + len(chunk)] == chunk

def test_page_for_offset():
    starts = [(0, 1), (15, 2), (27, 3)]
    assert page_for_offset(starts, 0) == 1
    assert page_for_offset(starts, 14) == 1
    assert page_for_offset(starts, 15) == 2
    assert page_for_offset(starts, 500) == 3

def test_page_for_offset_empty():
    assert page_for_offset([], 10) is None