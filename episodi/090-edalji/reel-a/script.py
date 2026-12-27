FORMAT = "reel"
CASE = "FASCICOLO N. 090 · L'AVVOCATO MIOPE"
SCENES = [
 [("Un avvocato così miope da leggere il giornale a pochi centimetri dagli occhi fu condannato a sette anni per attacchi notturni agli animali.", 0.3)],
 [("Era [George Edalji,|Giòrg Edàlgi,] figlio del vicario di un villaggio inglese, [Great Wyrley.|Greit Uàirli.]", 0.3)],
 [("Da anni la famiglia riceveva lettere anonime. Nel [1903,|millenovecentotré,] quando un pony fu ferito di notte, la polizia accusò proprio lui.", 0.3)],
 [("Condannato. Ma in cella, gli attacchi continuarono e diecimila persone firmarono per lui.", 0.3)],
 [("Poi arrivò il papà di [Sherlock Holmes,|Shèrlok Hòlms,] [Arthur Conan Doyle.|Àrtur Cònan Dòil.] Lo vide leggere col giornale sul viso: per lui, con quella vista, di notte nei campi non poteva muoversi.", 0.3)],
 [("Nel [1907|millenovecentosette] la grazia, ma nessun risarcimento. E quell'anno, anche per questo caso, nacque la Corte d'appello penale.", 0.3)],
 [("Storia completa, trenta minuti, su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
