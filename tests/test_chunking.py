from src.chunking import clean_page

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