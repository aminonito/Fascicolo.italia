FORMAT = "reel"
CASE = "FASCICOLO N. 033 · IL FISICO SCOMPARSO"
SCENES = [
 [("Primo settembre [1950.|millenovecentocinquanta.]", .05), ("Un fisico italiano parte da Roma in aereo con la moglie e i tre figli.", .05), ("Destinazione: Stoccolma, poi [Helsinki.|Èlsinki.]", .3)],
 [("Poi, il nulla.", .1), ("È Bruno Pontecorvo, allievo di Enrico Fermi.", .05), ("Lavora al centro atomico britannico di [Harwell.|Hàruel.]", .3)],
 [("A ottobre la sua scomparsa arriva nel Parlamento di Londra.", .05), ("E per cinque anni nessuno sa dove sia.", .3)],
 [("Nel [1955|millenovecentocinquantacinque] ricompare a Mosca, davanti ai giornalisti.", .05), ("Negherà sempre di aver lavorato alle armi atomiche.", .3)],
 [("Era una spia?", .1), ("Non è mai stato processato, e le versioni ancora oggi non coincidono.", .3)],
 [("Resta in Unione Sovietica a studiare i neutrini.", .05), ("Rivede l'Italia solo nel [1978,|settantotto,] ventotto anni dopo.", .1),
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
