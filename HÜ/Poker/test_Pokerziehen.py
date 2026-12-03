from Pokerziehen import check_Paar, check_Straight, prozentRechnen, statsInit, kartenZiehen, init
import pytest

def test_check_Paar_True():
    hand = [0, 13, 1, 2, 3]
    ergebnis = check_Paar(hand, 13)

    assert ergebnis is True

def test_check_Paar_False():
    hand = [0, 1, 2, 3, 4]
    ergebnis = check_Paar(hand, 13)

    assert ergebnis is False


def test_check_Straight_True():
    hand = [4, 1, 3, 2, 5]
    ergebnis = check_Straight(hand, 5)

    assert ergebnis is True

def test_check_Straight_False():
    hand = [1, 4, 7, 2, 0]
    ergebnis = check_Straight(hand, 5)

    assert ergebnis is False


def test_prozentRechnen_True():
    stats = statsInit()
    stats["Paar"] = 25
    stats["Straight"] = 10

    ergebnis = prozentRechnen(stats, 100)

    assert ergebnis["Paar"] == pytest.approx(0.25)  ## pytest.approx vergleicht kommazahlen inkl rundung; assert vergleicht ob True oder False
    assert ergebnis["Straight"] == pytest.approx(0.1)
    assert ergebnis["Flush"] == pytest.approx(0.0)

def test_prozentRechnen_False():
    stats = statsInit()

    with pytest.raises(ZeroDivisionError):  ## pytest.raises schaut ob der erwartete Error kommt, wenn ja dann bestanden
        prozentRechnen(stats, 0)


def test_kartenZiehen_True():
    deck = init(52)
    ergebnis = kartenZiehen(deck, 5, 52)

    assert len(ergebnis) == 5
    assert len(set(ergebnis)) == 5      ## set macht doppelte Zeichen weg
