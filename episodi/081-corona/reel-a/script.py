FORMAT = "reel"
CASE = "FASCICOLO N. 081 · I GIOIELLI DEL CASTELLO"
SCENES = [
 [("Dublino, [1907.|millenovecentosette.] I gioielli più preziosi d'Irlanda spariscono da una cassaforte mai forzata, e nessuno li ha mai ritrovati.", 0.3)],
 [("La cassaforte era troppo grande per la camera blindata e restò in una biblioteca. Le due chiavi le aveva solo il custode, sir Arthur [Vicars.|Vìcars.]", 0.3)],
 [("Il [6|sei] luglio la cassaforte è vuota: stella e distintivo di San Patrizio, [394|trecentonovantaquattro] pietre preziose. Il ladro ha perfino staccato il nastro.", 0.3)],
 [("Quattro giorni dopo arriva il re. [Scotland Yard|Scòtland Iàrd] manda un ispettore, ma il suo rapporto viene respinto, e poi sparisce.", 0.3)],
 [("Nel [1908|millenovecentootto] una commissione non cerca il ladro: giudica il custode, che viene licenziato. Nessuno è mai stato condannato.", 0.3)],
 [("La storia completa, trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
