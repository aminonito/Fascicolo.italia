FORMAT = "reel"
CASE = "FASCICOLO N. 044 · L'ORO D'ITALIA"
SCENES = [
 [("Nel [1943|millenovecentoquarantatré] un uomo prova a nascondere dietro un muro una parte dell'oro d'Italia.", .05), ("Un anno dopo lo condannano a trent'anni.", .3)],
 [("È il governatore della Banca d'Italia, Vincenzo Azzolini.", .05), ("Dopo l'armistizio, a Roma ci sono quasi centoventi tonnellate d'oro: i tedeschi le vogliono.", .3)],
 [("Il tentativo fallisce: l'oro va in treno a Milano, poi a Fortezza, in Alto Adige.", .3)],
 [("Nel [1944|millenovecentoquarantaquattro] una parte va in Germania: circa venticinque tonnellate non torneranno mai.", .3)],
 [("Al processo l'accusa chiede la morte: la condanna è a trent'anni.", .3)],
 [("Nel [1946|millenovecentoquarantasei] esce con l'amnistia.", .05), ("Nel [1948|millenovecentoquarantotto] la Cassazione: il fatto non costituisce reato.", .3)],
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
