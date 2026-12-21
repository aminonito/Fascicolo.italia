FORMAT = "reel"
CASE = "FASCICOLO N. 079 · IL CAVEAU DI PASQUA"
SCENES = [
 [("Il capo della banda aveva [76|settantasei] anni e, secondo le cronache, andò al colpo con la tessera gratuita del bus.", 0.3)],
 [("Londra, Pasqua [2015.|duemilaquindici.] Nel quartiere dei gioiellieri di [Hatton Garden,|Hàtton Gàrden,] uomini tra i [58|cinquantotto] e i [76|settantasei] anni si calano nel vano di un ascensore.", 0.3)],
 [("Con una carotatrice fanno tre fori nel muro del caveau. Ma dietro c'è un armadio imbullonato, e la pompa si rompe. Al mattino se ne vanno.", 0.3)],
 [("Il sabato sera tornano con una pompa nuova e aprono [73|settantatré] cassette. Bottino stimato: quattordici milioni di sterline.", 0.3)],
 [("Li tradiscono le telecamere, un'auto riconoscibile e le microspie. Condanne fino a dieci anni, e due terzi del bottino mai ritrovati.", 0.3)],
 [("La storia completa, circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
