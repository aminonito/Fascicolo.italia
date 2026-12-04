FORMAT = "reel"
CASE = "FASCICOLO N. 045 · IL TESORO DI BOSCOREALE"
SCENES = [
 [("Primavera [1895|milleottocentonovantacinque], vicino a Pompei: in una cantina per il vino sepolta dal Vesuvio salta fuori un tesoro romano.", .3)],
 [("Più di cento argenti e circa mille monete d'oro, sotto la cenere dal [79|settantanove] dopo Cristo.", .3)],
 [("Il terreno è di Vincenzo De Prisco, che scava a Boscoreale. Poche settimane dopo, gli argenti sono già a Parigi.", .3)],
 [("Al Louvre chiedono cinquecentomila franchi. Li compra il barone Edmond de Rothschild, che li regala al museo.", .3)],
 [("Lo Stato non trova i fondi per comprarli. In Italia è scandalo: nel [1902|millenovecentodue] arriva la prima legge nazionale di tutela.", .3)],
 [("Tra i pezzi, due coppe con scheletri di poeti e filosofi. Oggi il tesoro è ancora al Louvre.", .3)],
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
