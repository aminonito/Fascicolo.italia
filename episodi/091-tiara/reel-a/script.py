FORMAT = "reel"
CASE = "FASCICOLO N. 091 · LA TIARA DEL LOUVRE"
SCENES = [
 [("Nel [1896|milleottocentonovantasei] il [Louvre|Luvr] pagò duecentomila franchi per una corona d'oro creduta antica di oltre duemila anni. L'aveva fatta, due anni prima, un orafo di [Odessa.|Odèssa.]", 0.3)],
 [("Era la tiara di [Saitaferne:|Saitafèrne:] secondo l'iscrizione, un dono della città greca di [Olbia|Òlbia] a un re scita.", 0.3)],
 [("La vendevano due commercianti, i fratelli [Hochmann.|Hòcman.] Vienna e Londra non la vollero. Il [Louvre|Luvr] sì, il primo aprile.", 0.3)],
 [("Un archeologo tedesco disse: è falsa, niente patina. Il museo rispose che era solo invidia.", 0.3)],
 [("Sette anni dopo, un gioielliere scrisse a un giornale: l'ho visto fabbricarla. L'orafo, [Israel Rouchomovsky,|Israèl Rucomòvski,] a Parigi ne rifece un pezzo davanti agli esperti.", 0.3)],
 [("Credeva fosse un regalo per un archeologo. La tiara finì nei depositi. Lui, una medaglia d'oro.", 0.3)],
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
