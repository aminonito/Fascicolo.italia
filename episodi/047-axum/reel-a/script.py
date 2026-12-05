FORMAT = "reel"
CASE = "FASCICOLO N. 047 · LA STELE DI AXUM"
SCENES = [
 [("Nel [1937|millenovecentotrentasette] un obelisco di pietra alto circa ventiquattro metri viene portato dall'Etiopia a Roma, per ordine di Mussolini.", .3)],
 [("È la stele di [Axum,|Àksum,] scolpita circa millesettecento anni fa. A Roma la mettono davanti al ministero dell'Africa Italiana.", .3)],
 [("Nel [1947|millenovecentoquarantasette] il trattato di pace obbliga l'Italia a restituirla entro diciotto mesi. Non succede.", .3)],
 [("Passano accordi, petizioni e rinvii. Nel [2002|duemiladue] un fulmine la colpisce.", .3)],
 [("Nel [2005|duemilacinque] viene divisa in tre blocchi e riportata ad [Axum|Àksum] con un gigantesco aereo da carico: cinquantotto anni dopo il trattato.", .3)],
 [("Nel [2008|duemilaotto] torna in piedi, al suo posto.", .3)],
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
