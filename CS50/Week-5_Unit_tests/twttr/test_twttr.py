from twttr import shorten

def test_single_words():
    assert shorten("HARVARD") == "HRVRD"
    assert shorten("Harvard") == "Hrvrd"

def test_multiple_words():
    assert shorten("  one two  ") == "n tw"