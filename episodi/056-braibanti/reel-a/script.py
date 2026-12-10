FORMAT = "reel"
CASE = "FASCICOLO N. 056 · IL CASO BRAIBANTI"
SCENES = [
 [("Nel [1968|millenovecentosessantotto] un uomo viene condannato a nove anni di carcere. Non ha rubato, non ha fatto male a nessuno.", .3)],
 [("L'accusa: aver preso possesso della mente di un altro uomo. Il reato si chiamava plagio.", .3)],
 [("Lui è Aldo Braibanti: poeta, ex partigiano, studioso di formiche. L'altro è Giovanni, maggiorenne, che vive con lui a Roma.", .3)],
 [("Nel [1964|millenovecentosessantaquattro] il padre di Giovanni lo denuncia. Giovanni viene portato via e ricoverato per quindici mesi.", .3)],
 [("Braibanti resta in carcere circa due anni. È l'unica condanna per plagio nell'Italia repubblicana.", .3)],
 [("Nel [1981|millenovecentottantuno] la Corte costituzionale cancella quel reato: troppo vago per essere giudicato.", .3)],
 [("La storia completa, trenta minuti, è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
