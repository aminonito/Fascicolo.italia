FORMAT = "reel"
CASE = "FASCICOLO N. 096 · IL CAVALIERE BIANCO DI WALL STREET"
SCENES = [
 [("Nel [1929|millenovecentoventinove] un uomo fermò il panico alla Borsa di [New York.|Niu Iòrk.] Nove anni dopo partì in manette.", 0.3)],
 [("Si chiamava [Richard Whitney.|Rìciard Uìtni.] Il ventiquattro ottobre, giovedì nero, entrò nella sala e offrì duecentocinque dollari per le azioni [U.S. Steel.|Iu Es Stìl.]", 0.3)],
 [("I giornali lo chiamarono il cavaliere bianco di [Wall Street.|Uòll Strìt.] Poi diventò presidente della Borsa.", 0.3)],
 [("Ma i suoi affari andavano male. Così prese i titoli che gli erano affidati: del circolo dello yacht e del fondo per le famiglie dei membri della Borsa.", 0.3)],
 [("L'otto marzo del [1938|millenovecentotrentotto] la sua società fu sospesa. Si dichiarò colpevole: da cinque a dieci anni a [Sing Sing.|Sing Sìng.]", 0.3)],
 [("Migliaia di persone lo videro partire. E la Borsa cambiò le sue regole.", 0.3)],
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
