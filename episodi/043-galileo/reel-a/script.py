FORMAT = "reel"
CASE = "FASCICOLO N. 043 · IL PROCESSO A GALILEO"
SCENES = [
 [("Nel [1633|milleseicentotrentatré] un uomo di quasi settant'anni viene condannato per aver scritto che la Terra si muove.", .05), ("È Galileo Galilei.", .3)],
 [("Nel suo Dialogo, del [1632,|milleseicentotrentadue,] il Sole sta al centro e la Terra gli gira intorno.", .3)],
 [("A Roma, il [22|ventidue] giugno, l'Inquisizione lo giudica veementemente sospetto di eresia.", .05), ("Il libro è proibito.", .3)],
 [("Deve abiurare, e passa il resto della vita agli arresti, ad Arcetri.", .3)],
 [("Eppur si muove?", .05), ("Non ci sono prove che l'abbia detto: la frase compare in un libro solo nel [1757.|millesettecentocinquantasette.]", .3)],
 [("Nel [1992,|millenovecentonovantadue,] [359|trecentocinquantanove] anni dopo, Giovanni Paolo Secondo parla di un errore dei teologi.", .05), ("Ma nessun nuovo processo.", .3)],
 [("La storia completa è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
