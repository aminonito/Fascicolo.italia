FORMAT = "reel"
CASE = "FASCICOLO N. 034 · L'EVASIONE DAI PIOMBI"
SCENES = [
 [("Una sbarra di ferro appuntita, nascosta in una Bibbia, sotto un piatto di pasta al burro.", .1), ("Così, racconta Giacomo Casanova, la fa arrivare a un altro detenuto.", .3)],
 [("Venezia, [1755.|millesettecentocinquantacinque.]", .05), ("Lo arrestano e lo chiudono nei Piombi, sotto il tetto di Palazzo Ducale.", .05), ("Condanna: cinque anni.", .3)],
 [("Con la sbarra scava un buco sotto il letto.", .05), ("Ma pochi giorni prima della fuga lo spostano in un'altra cella.", .3)],
 [("Allora la sbarra passa a padre Balbi, che apre il soffitto.", .05), ("La notte del [31|trentuno] ottobre [1756|millesettecentocinquantasei] escono sul tetto.", .3)],
 [("Corde di lenzuola, un abbaino, le stanze del palazzo.", .05), ("Al mattino una guardia apre, credendoli chiusi dentro per sbaglio.", .3)],
 [("Poi una gondola, e la fuga attraverso le Alpi fino a Parigi.", .05), ("Quindici mesi dopo l'arresto.", .1),
  ("La storia completa è su YouTube:", .05), ("Fascicolo Italia.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
