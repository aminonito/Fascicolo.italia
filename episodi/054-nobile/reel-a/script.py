FORMAT = "reel"
CASE = "FASCICOLO N. 054 · LA TENDA ROSSA"
SCENES = [
 [("Nel [1928|millenovecentoventotto] un dirigibile italiano precipita sul ghiaccio, vicino al Polo Nord, con sedici uomini a bordo.", .3)],
 [("Dieci finiscono sul pack, sei spariscono con l'involucro. I superstiti si riparano in una tenda rossa.", .3)],
 [("Il [23|ventitré] giugno atterra un aereo svedese: l'ordine è portare via per primo il comandante ferito, Umberto Nobile.", .3)],
 [("Lui protesta, ma parte. Gli ultimi saranno salvati da un rompighiaccio il [12|dodici] luglio.", .3)],
 [("Nel [1929|millenovecentoventinove] un'inchiesta lo ritiene responsabile e gli rimprovera di essere partito per primo. Lui si dimette.", .3)],
 [("Solo nel [1945|millenovecentoquarantacinque] l'aeronautica lo riabilita: sedici anni dopo.", .3)],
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
