import random


def init(anzahlKarten : int) -> int:
    Deck = []
    for i in range(0, anzahlKarten):
        Deck.append(i)

    return Deck


def statsInit() -> dict[str, int]:
    stats = {}

    stats["RoyalFlush"] = 0
    stats["StraightFlush"] = 0
    stats["Vierling"] = 0
    stats["FullHouse"] = 0
    stats["Flush"] = 0
    stats["Straight"] = 0
    stats["Drilling"] = 0
    stats["ZweiPaar"] = 0
    stats["Paar"] = 0

    return stats


def prozentRechnen(stats : dict[str, int], anzahlZiehungen : int) -> dict[str, float]:
    stats["RoyalFlush"] = stats["RoyalFlush"] / anzahlZiehungen
    stats["StraightFlush"] = stats["StraightFlush"] / anzahlZiehungen
    stats["Vierling"] = stats["Vierling"] / anzahlZiehungen
    stats["FullHouse"] = stats["FullHouse"] / anzahlZiehungen
    stats["Flush"] = stats["Flush"] / anzahlZiehungen
    stats["Straight"] = stats["Straight"] / anzahlZiehungen
    stats["Drilling"] = stats["Drilling"] / anzahlZiehungen
    stats["ZweiPaar"] = stats["ZweiPaar"] / anzahlZiehungen
    stats["Paar"] = stats["Paar"] / anzahlZiehungen

    return stats
    

def kartenZiehen(Deck : int, kartenProHand : int, anzahlKarten : int) -> int:
    a = anzahlKarten - 1 
    hand = []
    for i in range(0, kartenProHand):
        x = random.randint(0, a-i)
        hand.append(Deck[x])
        Deck[x] = Deck[a-i]
        Deck[a-i] = hand[i]

    return hand


def check_Paar(hand : int, kartenProFarbe : int) -> bool:
    for i in hand:
        for z in hand:
            if z == i:
                break
            if i % kartenProFarbe == z % kartenProFarbe:
                return True

    return False


def check_Drilling(hand : int, kartenProFarbe : int) -> bool:
    for a in hand:
        for b in hand:
            for c in hand:
                if a == b or a == c or b == c:
                    break
                if a % kartenProFarbe == b % kartenProFarbe == c % kartenProFarbe:
                    return True

    return False


def check_Vierling(hand : int, kartenProFarbe : int) -> bool:
    for a in hand:
        for b in hand:
            for c in hand:
                for d in hand:
                    if a == b or a == c or a == d or b == c or b == d or c == d:
                        break
                    if a % kartenProFarbe == b % kartenProFarbe == c % kartenProFarbe == d % kartenProFarbe:
                        return True

    return False


def check_ZweiPaar(hand : int, kartenProFarbe : int) -> bool:
    counter = 0
    for i in hand:
        for z in hand:
            if z == i:
                break
            if i % kartenProFarbe == z % kartenProFarbe:
                counter += 1

    return counter == 2


def check_Flush(hand : int, kartenProFarbe : int) -> bool:
    farbe = hand[0] // kartenProFarbe

    for i in hand:
        if i // kartenProFarbe != farbe:
            return False

    return True


def check_Straight(hand : int, kartenProHand : int) -> bool:
    hand.sort()
    for i in range(1, kartenProHand):
        if hand[i] != hand[i-1] +1:
            return False

    return True


def check_FullHouse(hand : int, kartenProFarbe : int) -> bool:
    if not check_Drilling(hand, kartenProFarbe):
        return  False

    for i in hand:
        rest = []
        for a in hand:
            if a % kartenProFarbe != i % kartenProFarbe:
                rest.append(a)

        if len(rest) == 2:
            return check_Paar(rest, kartenProFarbe)

    return False


def check_StraightFlush(hand : int, kartenProFarbe : int, kartenProHand : int) -> bool:
    return True if (check_Flush(hand, kartenProFarbe) and check_Straight(hand, kartenProHand)) else False


def check_RoyalFlush(hand, kartenProFarbe):
    if not check_Flush(hand, kartenProFarbe):
        return False

    werte = []
    for i in hand:
        werte.append(i % kartenProFarbe)

    werte.sort()
    return werte == [8, 9, 10, 11, 12]


def spielen(anzahlZiehungen : int, anzahlKarten : int, kartenProHand : int, kartenProFarbe : int) -> None:
    Deck = init(anzahlKarten)
    stats = statsInit()

    for i in range (0, anzahlZiehungen):
        hand = kartenZiehen(Deck, kartenProHand, anzahlKarten)
        if check_RoyalFlush(hand, kartenProFarbe):
            stats["RoyalFlush"] += 1
            continue
        if check_StraightFlush(hand, kartenProFarbe, kartenProHand):
            stats["StraightFlush"] += 1
            continue
        if check_Vierling(hand, kartenProFarbe):
            stats["Vierling"] += 1
            continue
        if check_FullHouse(hand, kartenProFarbe):
            stats["FullHouse"] += 1
            continue
        if check_Flush(hand, kartenProFarbe):
            stats["Flush"] += 1
            continue
        if check_Straight(hand, kartenProHand):
            stats["Straight"] += 1
            continue   
        if check_Drilling(hand, kartenProFarbe):
            stats["Drilling"] += 1
            continue
        if check_ZweiPaar(hand, kartenProFarbe):
            stats["ZweiPaar"] += 1
            continue
        if check_Paar(hand, kartenProFarbe):
            stats["Paar"] += 1
            continue

    print(stats)
    print(prozentRechnen(stats, anzahlZiehungen))



if __name__ == "__main__":
    anzahlKarten = 52
    kartenProHand = 5
    kartenProFarbe = 13
    try:
        anzahlZiehungen = int(input("Wie viele Ziehungen?"))
        spielen(anzahlZiehungen, anzahlKarten, kartenProHand, kartenProFarbe)
    except Exception as e:
        print(f"Fehler: {e}")
        sys.exit(1)
