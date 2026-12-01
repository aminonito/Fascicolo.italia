FORMAT = "reel"
CASE = "FASCICOLO N. 039 · IL QUADRO CATTURATO IN MARE"
SCENES = [
 [("Nel [1473|millequattrocentosettantatré] un banchiere fiorentino aspetta un quadro enorme da Bruges.", .05), ("Non arriverà mai.", .3)],
 [("È il Giudizio universale di Hans [Memling:|Mèmling:] un trittico largo circa tre metri, ordinato da Angelo [Tani|Tàni] della banca dei Medici.", .3)],
 [("Ad aprile la nave che lo porta in Italia viene catturata da un corsaro di Danzica, Paul [Beneke.|Bèneke.]", .05), ("È in corso una guerra con l'Inghilterra.", .3)],
 [("Il quadro finisce in una chiesa di Danzica.", .05), ("Arrivano proteste e cause, fino alla corte del papa.", .05), ("Non torna niente.", .3)],
 [("Poi lo chiede uno zar, Napoleone lo porta al [Louvre,|Luvr,] e nel dopoguerra i sovietici a Leningrado.", .3)],
 [("Ma torna sempre a Danzica.", .05), ("In Italia non è mai arrivato: da più di cinquecentocinquanta anni.", .3)],
 [("La storia completa è su YouTube:", .05), ("Fascicolo Italia.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
