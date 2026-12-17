FORMAT = "reel"
CASE = "FASCICOLO N. 071 · VOLO 305"
SCENES = [
 [("Novembre [1971.|millenovecentosettantuno.] Un uomo in giacca e cravatta salta da un aereo, di notte, con [200.000|duecentomila] dollari. Mai più trovato.", 0.3)],
 [("Sul volo per [Seattle|Siàtol] passa un biglietto a una hostess: ho una bomba nella valigetta.", 0.3)],
 [("Vuole [200.000|duecentomila] dollari e quattro paracadute. A [Seattle|Siàtol] libera i [36|trentasei] passeggeri, prende i soldi e riparte.", 0.3)],
 [("Di notte, sotto la pioggia, apre la scaletta posteriore e salta. A [Reno,|Rìno,] lui non c'è più.", 0.3)],
 [("Lo chiamano [D. B. Cooper,|Di Bi Kùper,] ma è un errore dei giornali: sul biglietto c'era [Dan Cooper.|Dèn Kùper.]", 0.3)],
 [("Nel [1980|millenovecentottanta] un bambino trova [5.800|cinquemilaottocento] dollari in un fiume: sono i suoi. Di lui, nessuna traccia.", 0.3)],
 [("La storia completa, di trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
