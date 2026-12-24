FORMAT = "reel"
CASE = "FASCICOLO N. 084 · 11 GIORNI"
SCENES = [
 [("Una scrittrice famosa sparisce di notte. Undici giorni dopo la ritrovano in un albergo, registrata con il cognome della donna amata da suo marito.", 0.3)],
 [("È [Agatha Christie,|Àgata Christi,] dicembre [1926.|millenovecentoventisei.] La sua auto viene trovata la mattina dopo vicino a una cava, con i fari accesi e una pelliccia dentro.", 0.3)],
 [("La cercano migliaia di volontari, i cani da fiuto, perfino degli aerei. [Arthur Conan Doyle|Àrtur Cònan Dòil] porta un suo guanto a una medium.", 0.3)],
 [("Il quattordici dicembre, a [Harrogate,|Hàrrogheit,] a oltre trecento chilometri, la riconoscono i musicisti dell'albergo termale. Nel registro aveva scritto: [Teresa Neele.|Teresa Nìil.]", 0.3)],
 [("I medici parlano di perdita di memoria. Lei, di quegli undici giorni, non scriverà mai.", 0.3)],
 [("La storia completa, circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
