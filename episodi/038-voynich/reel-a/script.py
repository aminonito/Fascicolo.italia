FORMAT = "reel"
CASE = "FASCICOLO N. 038 · IL LIBRO ILLEGGIBILE"
SCENES = [
 [("Esiste un libro che da circa seicento anni nessuno riesce a leggere.", .05), ("Le sue lettere non appartengono a nessun alfabeto conosciuto.", .3)],
 [("Più di duecento pagine di piante difficili da riconoscere, stelle e strane vasche collegate da tubi.", .3)],
 [("Secondo una lettera del [1665,|milleseicentosessantacinque,] l'imperatore Rodolfo secondo lo pagò seicento ducati.", .3)],
 [("Nel [1912|millenovecentododici] un libraio antiquario, [Wilfrid Voynich,|Uìlfrid Vòinich,] lo compra in segreto dai gesuiti, in una villa vicino a Roma.", .3)],
 [("Ci provano grandi crittografi americani, come William [Friedman.|Frìdman.]", .05), ("Nessuno ci riesce.", .3)],
 [("Nel [2009|duemilanove] la pergamena viene datata con il carbonio quattordici: primi del Quattrocento.", .05), ("Oggi è a [Yale.|Iéil.]", .05), ("E resta un mistero.", .3)],
 [("La storia completa è su YouTube:", .05), ("Fascicolo Italia.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
