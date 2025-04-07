from scrabble.Model.Letter import Letter


def test_letter():
    a = Letter("A", 1)
    a_bis = Letter("A", 1)
    b = Letter("B", 1)
    a2 = Letter("A", 2)

    assert a.get_letter() == "A"
    assert a.get_value() == 1
    assert str(a) == "Letter(A, 1, False)"
    assert a == a_bis
    assert a != b
    assert a != a2
    assert a.is_blank() == False

    c = Letter("?", 0, True)
    assert c.get_letter() == "?"
    assert c.get_value() == 0
    assert c.is_blank() == True

    c.set_blank_letter("A")
    assert c.get_letter() == "A"
    assert c.get_value() == 0
    assert c.is_blank() == True

    c_bis = Letter("A", 0, True)

    try:
        c_bis.set_blank_letter("A")
        assert False
    except AssertionError:
        pass

    d = Letter("D", 2, True)

    try:
        d.set_blank_letter("A")
        assert False
    except AssertionError:
        pass
