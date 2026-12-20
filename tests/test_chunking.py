from src.chunking import clean_page, chunk_text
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