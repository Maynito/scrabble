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
