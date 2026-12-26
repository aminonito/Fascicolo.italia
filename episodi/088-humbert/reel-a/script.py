FORMAT = "reel"
CASE = "FASCICOLO N. 088 · LA CASSAFORTE VUOTA"
SCENES = [
 [("Per vent'anni una donna ottenne prestiti milionari mostrando una cassaforte chiusa: dentro, diceva, c'erano cento milioni di franchi.", 0.3)],
 [("Parigi, fine Ottocento. [Thérèse|Terès] [Humbert|Umbèr] racconta di aver salvato su un treno un milionario americano, che le ha lasciato tutto.", 0.3)],
 [("Ma due nipoti contestano il testamento. Finché la causa dura, la cassaforte resta sigillata, e i banchieri le prestano soldi.", 0.3)],
 [("Nel maggio [1902|millenovecentodue] un giudice fa aprire la cassaforte. È praticamente vuota. Il milionario non è mai esistito, e i nipoti erano i fratelli di [Thérèse.|Terès.]", 0.3)],
 [("Arrestata a Madrid, nel [1903|millenovecentotré] è condannata a cinque anni, come il marito. Quanti soldi siano spariti, nessuno lo sa con certezza.", 0.3)],
 [("La storia completa, circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
