FORMAT = "reel"
CASE = "FASCICOLO N. 078 · LE CORNICI VUOTE"
SCENES = [
 [("Due finti poliziotti, ottantuno minuti, tredici capolavori spariti. E le cornici sono ancora appese, vuote.", 0.3)],
 [("Boston, [18|diciotto] marzo [1990.|millenovecentonovanta.] Due uomini in divisa suonano al museo Isabella Stewart [Gardner.|Gàrdner.] La guardia li fa entrare, contro le regole.", 0.3)],
 [("Le guardie finiscono ammanettate nel seminterrato. Spariscono un [Vermeer,|Vermìr,] tre [Rembrandt,|Rèmbrant,] un [Manet,|Manè,] cinque disegni di [Degas.|Degà.]", 0.3)],
 [("Valore stimato oggi: cinquecento milioni di dollari. Nessuno è mai stato condannato, e la ricompensa è di dieci milioni.", 0.3)],
 [("Il testamento della fondatrice vieta di cambiare le sale. Così le cornici vuote restano appese, in attesa.", 0.3)],
 [("La storia completa, circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
