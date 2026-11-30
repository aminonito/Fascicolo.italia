FORMAT = "reel"
CASE = "FASCICOLO N. 037 · LA DIVA IN CELLA"
SCENES = [
 [("Maggio [1982.|millenovecentoottantadue.]", .05), ("Una delle attrici italiane più famose al mondo torna a Roma sapendo che finirà in carcere.", .05), ("È Sophia Loren.", .3)],
 [("Ha una condanna a trenta giorni per tasse non pagate.", .05), ("Secondo più fonti, sui redditi dei primi anni Sessanta.", .3)],
 [("Vive all'estero, in Svizzera.", .05), ("Ma il [19|diciannove] maggio atterra a Fiumicino, tra fotografi e polizia.", .3)],
 [("La portano nel carcere femminile di Caserta.", .05), ("Ne esce dopo diciassette giorni.", .3)],
 [("E un'altra lite con il fisco, sui redditi del [1974,|millenovecentosettantaquattro,] dura decenni.", .3)],
 [("Nel [2013|duemilatredici] la Cassazione le dà ragione: su quel reddito il condono vale al sessanta per cento, non al settanta.", .05), ("Si chiude una storia di quasi quarant'anni.", .3)],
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
