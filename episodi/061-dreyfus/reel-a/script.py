FORMAT = "reel"
CASE = "FASCICOLO N. 061 · L'AFFARE DREYFUS"
SCENES = [
 [("Un foglio strappato, ripescato da un cestino. Per quel foglio un innocente passa oltre quattro anni su un'isola.", .3)],
 [("Parigi, [1894.|milleottocentonovantaquattro.] Dal cestino dell'addetto militare tedesco spunta un elenco di segreti.", .3)],
 [("Sospettano il capitano [Alfred Dreyfus,|Àlfred Drèifus,] alsaziano ed ebreo: la calligrafia, dicono, somiglia.", .3)],
 [("Processo a porte chiuse e fascicolo segreto, con un biglietto dell'addetto italiano [Panizzardi|Panizzàrdi] su un certo D.", .3)],
 [("Condannato, degradato, spedito all'Isola del Diavolo.", .3)],
 [("Poi spunta un altro nome, che gli storici indicano come il vero autore: il maggiore [Esterhazy.|Ésterasi.] L'esercito lo assolve.", .3)],
 [("[Zola|Zolà] pubblica [J'accuse.|Jacùs.] Nel [1906,|millenovecentosei,] quasi dodici anni dopo, la condanna è cancellata.", .3)],
 [("La storia completa è su YouTube: [Fascicolo|Fascìcolo] Italia. Seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
