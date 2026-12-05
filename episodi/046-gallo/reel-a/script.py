FORMAT = "reel"
CASE = "FASCICOLO N. 046 · IL CASO GALLO"
SCENES = [
 [("Ottobre [1954,|millenovecentocinquantaquattro,] Avola, in Sicilia: il contadino Paolo Gallo sparisce. Restano tracce di sangue e il suo berretto.", .3)],
 [("Viene arrestato il fratello Salvatore, con cui era in lite. Il corpo non si trova, ma Salvatore prende l'ergastolo.", .3)],
 [("Due testimoni dicono di aver visto Paolo vivo: vengono arrestati.", .3)],
 [("Sette anni dopo, il giornalista Enzo [Asciolla|Asciòlla] segue un quaderno e una firma. Nel [1961|millenovecentosessantuno] Paolo è trovato vivo.", .3)],
 [("Riaprire il processo era quasi impossibile: nel [1965|millenovecentosessantacinque] il Parlamento cambia la legge.", .3)],
 [("Nel [1966|millenovecentosessantasei] l'ergastolo viene cancellato. Resta una pena per lesioni, già scontata.", .3)],
 [("Tutta la storia è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
