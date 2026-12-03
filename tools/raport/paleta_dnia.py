"""TECZA TYGODNIA - caly raport w kolorze dnia (szef 3.12.2026 21:36: "caly raport codziennie ma miec inny kolor
tak jak teczka - od czerwonego w poniedzialek do fioletowego w niedziele, CALY raport", nie tylko tytul).
Uzycie w build.py karuzeli 10:00:
    from paleta_dnia import paleta      # sys.path.append(r"...\\tools\\raport")
    P = paleta()                         # albo paleta(dzien_tygodnia 0-6)
    A, B = P["A"], P["B"]                # kolor dnia + drugi akcent (gradient tytulu)
    tlo:  radial-gradient(circle at 85% 0%, P["bg1"] 0, P["bg2"] 40%, P["bg3"] 100%)
    karty: linear-gradient(135deg, P["card"]99, P["card2"]99), ramka A+"55"
    siatka: A+"0b", poswiata: A+"22", szary tekst pomocniczy: P["muted"]
ZADNEGO stalego fioletu/magenty (#3a1340, #1a0c22, #2a1433, #ff4fd8, #b9a9c4) - wszystko z palety dnia.
Kolory wzrostu/spadku (zielony/czerwony) zostaja stale, zeby liczby byly czytelne."""
import datetime

PALETA = {
    0: dict(nazwa="pon czerwony",    A="#FF3B3B", B="#FF8A5C", bg1="#40131a", bg2="#220c0f", bg3="#0d0607", card="#3a1418", card2="#1c0a0c", muted="#c9a9ac"),
    1: dict(nazwa="wt pomaranczowy", A="#FF8A1F", B="#FFC15C", bg1="#40260f", bg2="#22140a", bg3="#0d0906", card="#3a2412", card2="#1c1209", muted="#c9b6a3"),
    2: dict(nazwa="sr zolty",        A="#FFD21F", B="#FFF07A", bg1="#3d3510", bg2="#201c0a", bg3="#0c0b06", card="#383012", card2="#1b1709", muted="#c9c2a3"),
    3: dict(nazwa="czw zielony",     A="#2EE66B", B="#9CFF5C", bg1="#0f3a20", bg2="#0a2012", bg3="#060c08", card="#12331d", card2="#09190e", muted="#a6c4af"),
    4: dict(nazwa="pt niebieski",    A="#1FA8FF", B="#5CE1FF", bg1="#0f2a40", bg2="#0a1722", bg3="#06090d", card="#12273a", card2="#09131c", muted="#a6b8c9"),
    5: dict(nazwa="sob indygo",      A="#5B5BFF", B="#9A8CFF", bg1="#18184a", bg2="#0e0e26", bg3="#07070e", card="#1a1a40", card2="#0d0d20", muted="#adadcc"),
    6: dict(nazwa="nd fioletowy",    A="#B44BFF", B="#FF6AD8", bg1="#33134a", bg2="#1b0c26", bg3="#0b060e", card="#2e1440", card2="#170a20", muted="#bba9c9"),
}

def paleta(dzien=None):
    if dzien is None:
        dzien = datetime.date.today().weekday()
    return PALETA[dzien]

if __name__ == "__main__":
    for k, v in PALETA.items():
        print(k, v["nazwa"], v["A"], v["bg1"])
