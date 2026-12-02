FORMAT = "reel"
CASE = "FASCICOLO N. 040 · L'INVENTORE E I 10 DOLLARI"
SCENES = [
 [("Dicembre [1874.|milleottocentosettantaquattro.]", .05), ("Un inventore italiano non riesce a trovare dieci dollari.", .3)],
 [("È Antonio [Meucci,|Meùcci,] fiorentino emigrato a New York.", .05), ("Da anni lavora a un apparecchio che porta la voce in un filo.", .3)],
 [("Nel [1871|milleottocentosettantuno] deposita un avviso, un caveat, da rinnovare ogni anno con dieci dollari.", .3)],
 [("Alla fine del [1874|milleottocentosettantaquattro] il caveat scade.", .05), ("Nel marzo del [1876|milleottocentosettantasei] il brevetto del telefono va ad Alexander Graham [Bell.|Bel.]", .3)],
 [("Nel [1887|milleottocentottantasette] un tribunale dà ragione alla [Bell.|Bel.]", .05), ("[Meucci|Meùcci] muore povero nel [1889.|milleottocentottantanove.]", .3)],
 [("Nel [2002|duemiladue] la Camera degli Stati Uniti riconosce il suo lavoro.", .05), ("Ma non dice che il telefono è suo.", .3)],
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
