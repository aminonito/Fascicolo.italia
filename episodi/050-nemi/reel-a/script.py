FORMAT = "reel"
CASE = "FASCICOLO N. 050 · LE NAVI DI NEMI"
SCENES = [
 [("Due navi lunghe circa settanta metri restano quasi duemila anni sul fondo di un lago vicino a Roma.", .3)],
 [("Sono le navi dell'imperatore [Caligola,|Calìgola,] nel lago di [Nemi.|Nèmi.] Per secoli nessuno riesce a tirarle su.", .3)],
 [("Tra il [1928|millenovecentoventotto] e il [1932|millenovecentotrentadue] il lago viene abbassato di oltre venti metri, e le navi tornano all'aria.", .3)],
 [("Finiscono in un museo. Ma la notte del [31|trentuno] maggio [1944|millenovecentoquarantaquattro] un incendio le distrugge.", .3)],
 [("Una commissione accusa i soldati tedeschi, un libro del [2023|duemilaventitré] l'artiglieria alleata. Le versioni non coincidono.", .3)],
 [("Nel [2017|duemiladiciassette] un pezzo di pavimento torna da New York: era diventato un tavolino.", .3)],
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
