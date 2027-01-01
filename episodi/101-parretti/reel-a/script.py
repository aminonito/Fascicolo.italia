FORMAT = "reel"
CASE = "FASCICOLO N. 101 · IL CAMERIERE CHE COMPRÒ HOLLYWOOD"
SCENES = [
 [("Faceva il cameriere a [Orvieto.|Orvièto.] Nel [1990|millenovecentonovanta] comprò uno degli studi più famosi di [Hollywood:|Òliud:] la [Metro-Goldwyn-Mayer.|Mètro Gòldin Mèier.]", 0.3)],
 [("Si chiama [Giancarlo Parretti.|Giancàrlo Parrètti.] Dopo alberghi e giornali, compra a [Los Angeles|Los Ènggeles] una casa di produzione in difficoltà.", 0.3)],
 [("Per la [MGM|Emme Gi Emme] paga circa un miliardo e duecento milioni di dollari, in gran parte prestati da una banca: la filiale olandese del [Crédit Lyonnais.|Credì Lionè.]", 0.3)],
 [("In pochi mesi lo studio non paga più i conti, i film si fermano, i contabili vengono licenziati.", 0.3)],
 [("Nel [1991|millenovecentonovantuno] i creditori lo portano in tribunale e la banca si prende lo studio.", 0.3)],
 [("Nel [1999|millenovecentonovantanove] un tribunale di Parigi lo condanna in contumacia a quattro anni per frode. Lui è già in Italia.", 0.3)],
 [("Tutta la storia, circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
