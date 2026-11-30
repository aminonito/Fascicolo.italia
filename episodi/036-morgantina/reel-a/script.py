FORMAT = "reel"
CASE = "FASCICOLO N. 036 · LA DEA IN TRE PEZZI"
SCENES = [
 [("Una statua greca alta più di due metri, divisa in tre pezzi e venduta per diciotto milioni di dollari.", .05), ("È la dea di Morgantina.", .3)],
 [("Fine anni Settanta: vicino ad [Aidone,|Aidòne,] in Sicilia, qualcuno la scava di nascosto.", .05), ("Lascia l'isola in tre pezzi.", .3)],
 [("Secondo i giornali, passa il confine sotto le carote.", .05), ("Il venditore dirà: è di famiglia dal [1939.|millenovecentotrentanove.]", .3)],
 [("Nel [1988|millenovecentoottantotto] un grande museo della California la compra per diciotto milioni di dollari.", .3)],
 [("I magistrati di [Enna|Ènna] indagano.", .05), ("E la prova arriva dalla pietra: il calcare risulta compatibile con la Sicilia.", .3)],
 [("Dopo un accordo, nel [2011|duemilaundici] la dea torna ad [Aidone:|Aidòne:] più di trent'anni dopo.", .3)],
 [("Il suo vero nome? Ancora oggi nessuno lo sa.", .1), ("La storia completa è su YouTube:", .05), ("Fascicolo Italia.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
