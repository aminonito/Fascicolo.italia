FORMAT = "reel"
CASE = "FASCICOLO N. 058 · IL CASO GULOTTA"
SCENES = [
 [("Diciotto anni, muratore. In una notte del febbraio [1976|millenovecentosettantasei] firma la confessione di un delitto mai commesso.", .3)],
 [("È Giuseppe [Gulotta,|Gulòtta,] di [Alcamo.|Àlcamo.] Poco prima, nella casermetta di [Alcamo|Àlcamo] Marina, erano stati uccisi due carabinieri.", .3)],
 [("Un uomo fermato con due pistole fa il suo nome, poi ritratta. Troppo tardi.", .3)],
 [("Nove processi. Nel [1990,|millenovecentonovanta,] ergastolo definitivo.", .3)],
 [("Nel [2008|duemilaotto] un ex carabiniere racconta che le confessioni furono estorte con violenze. Nel [2012|duemiladodici] la corte d'appello di [Reggio|Règgio] Calabria lo assolve.", .3)],
 [("Ventidue anni in carcere da innocente. Risarcimento: sei milioni e mezzo di euro.", .3)],
 [("La storia completa, circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
