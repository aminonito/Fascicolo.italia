FORMAT = "reel"
CASE = "FASCICOLO N. 089 · IL GOYA E LA TV"
SCENES = [
 [("Nel [1961|millenovecentosessantuno] sparì un Goya da centoquarantamila sterline dalla National Gallery. Quattro anni dopo, un pensionato disse: l'ho preso io. Il motivo? La televisione.", 0.3)],
 [("Si chiamava [Kempton Bunton|Kèmpton Bàntan], di [Newcastle,|Niùcasol,] ed era già finito in carcere per protesta contro il canone TV.", 0.3)],
 [("Lettere anonime chiedevano centoquarantamila sterline in beneficenza, per pagare il canone agli anziani. Nessuno pagò.", 0.3)],
 [("Nel [1965|millenovecentosessantacinque] il quadro ricomparve in un deposito bagagli a [Birmingham.|Bèrmingam.] Poi [Bunton|Bàntan] si presentò alla polizia.", 0.3)],
 [("Al processo fu assolto per il quadro: non voleva tenerlo. Tre mesi solo per la cornice, mai ritrovata. E nel [1969|millenovecentosessantanove] suo figlio confessò: era stato lui.", 0.3)],
 [("La storia completa, trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
