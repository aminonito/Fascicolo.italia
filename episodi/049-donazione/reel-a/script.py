FORMAT = "reel"
CASE = "FASCICOLO N. 049 · LA DONAZIONE DI COSTANTINO"
SCENES = [
 [("Per più di seicento anni un documento falso ha raccontato che l'imperatore Costantino aveva donato al papa Roma e l'Occidente.", .3)],
 [("È la Donazione di Costantino, scritta secoli dopo, probabilmente nell'ottavo secolo.", .3)],
 [("Nel [1440|millequattrocentoquaranta] un prete e umanista romano, Lorenzo [Valla,|Vàlla,] lo smonta con la grammatica.", .3)],
 [("Il testo usa parole che ai tempi di Costantino non si usavano, come satrapi, e un latino di secoli più tardo.", .3)],
 [("Valla lavora per il re Alfonso d'Aragona, in conflitto con il papa. Lo scritto è stampato solo nel [1517.|millecinquecentodiciassette.]", .3)],
 [("Poi finisce all'Indice dei libri proibiti. Oggi gli storici concordano: è un falso.", .3)],
 [("La storia completa, di circa trenta minuti, è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
