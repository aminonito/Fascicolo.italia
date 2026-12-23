FORMAT = "reel"
CASE = "FASCICOLO N. 082 · LO SCHEMA MADOFF"
SCENES = [
 [("Sugli estratti conto dei suoi clienti c'erano quasi [65|sessantacinque] miliardi di dollari. Gran parte di quei soldi non è mai esistita.", 0.3)],
 [("Bernard [Madoff|Mèidof] aveva cominciato nel [1960|millenovecentosessanta] con cinquemila dollari risparmiati facendo il bagnino. Arrivò a presiedere il [Nasdaq,|Nàsdac,] la borsa elettronica americana.", 0.3)],
 [("Ai clienti prometteva guadagni regolari, anno dopo anno. Ma non investiva: chi ritirava veniva pagato con i soldi di chi arrivava.", 0.3)],
 [("Un analista di Boston lo segnalò all'autorità di borsa per la prima volta nel [2000.|duemila.] Per otto anni, nessuno lo fermò.", 0.3)],
 [("Nel dicembre [2008|duemilaotto] i soldi finiscono. [Madoff|Mèidof] confessa ai figli, e il giorno dopo viene arrestato. La condanna: centocinquanta anni.", 0.3)],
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
