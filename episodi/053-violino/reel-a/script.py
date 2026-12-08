FORMAT = "reel"
CASE = "FASCICOLO N. 053 · IL VIOLINO RUBATO"
SCENES = [
 [("Un violino fatto a Cremona nel [1713|millesettecentotredici] sparisce alla Carnegie Hall di New York, il [28|ventotto] febbraio [1936.|millenovecentotrentasei.]", .3)],
 [("Mentre Bronisław [Huberman|Ùberman] suona un altro violino, lo Stradivari sparisce dal camerino.", .3)],
 [("L'assicurazione paga trentamila dollari. Poi, per quasi cinquant'anni, nessuna traccia.", .3)],
 [("Nel [1985|millenovecentottantacinque] un violinista dei locali, Julian [Altman,|Àltman,] sul letto di morte confessa alla moglie di averlo avuto lui.", .3)],
 [("Nel [1987|millenovecentottantasette] la vedova lo restituisce all'assicurazione e riceve oltre duecentosessantamila dollari.", .3)],
 [("Nel [2001|duemilauno] lo compra il violinista Joshua [Bell,|Bèll,] per poco meno di quattro milioni di dollari.", .3)],
 [("La storia completa, di circa trenta minuti, è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
