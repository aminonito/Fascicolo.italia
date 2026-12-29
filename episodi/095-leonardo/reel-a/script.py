FORMAT = "reel"
CASE = "FASCICOLO N. 095 · IL LEONARDO RUBATO DA 2 FINTI TURISTI"
SCENES = [
 [("Due finti turisti entrano in un castello scozzese. Ne escono da una finestra, con un [Leonardo.|Leonàrdo.]", 0.3)],
 [("È il ventisette agosto del [2003,|duemilatré,] alle undici. Il castello è [Drumlanrig.|Dramlànrig.] Il quadro, la Madonna dei fusi, del [1501.|millecinquecentouno.]", 0.3)],
 [("Alla guida dicono: tranquilla, siamo della polizia, è un'esercitazione. Poi via, su una [Golf|Gòlf] bianca.", 0.3)],
 [("Per quattro anni, nessuna traccia. Poi, il quattro ottobre del [2007,|duemilasette,] la polizia fa irruzione in uno studio legale di [Glasgow.|Glàsgou.] Il [Leonardo|Leonàrdo] è lì.", 0.3)],
 [("Era una trappola della polizia, con agenti sotto copertura. Nel [2010|duemiladieci] cinque uomini vanno a processo. Nessuno viene condannato.", 0.3)],
 [("E per il furto di quella mattina, non è mai stato condannato nessuno.", 0.3)],
 [("La storia completa, di circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
