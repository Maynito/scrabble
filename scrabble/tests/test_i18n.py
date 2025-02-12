import scrabble.View.i18n as i18n

def test_change_language():

    assert i18n._("test_en") == "test_en"
    i18n.change_language("fr")
    assert i18n._("test_en") == "test_fr"
    i18n.change_language("es")
    assert i18n._("test_en") == "test_es"





