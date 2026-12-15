FORMAT = "reel"
CASE = "FASCICOLO N. 067 · IL PITTORE CHE TRUFFÒ GÖRING"
SCENES = [
 [("Rischiava la pena di morte per un quadro venduto ai nazisti. Si salvò dimostrando che era falso: l'aveva dipinto lui.", .3)],
 [("Maggio [1945:|millenovecentoquarantacinque:] in una miniera di sale in Austria, tra i quadri di [Göring,|Ghèring,] spunta un [Vermeer|Vermèer] mai visto.", .3)],
 [("Chi l'ha venduto? Un pittore olandese, [Han van Meegeren.|Han van Mèeghren.] Viene arrestato: l'accusa è di aver aiutato il nemico.", .3)],
 [("Lui confessa: quel quadro l'ho dipinto io. Come la Cena di [Emmaus,|Èmmaus,] comprata per un museo di Rotterdam per [520.000|cinquecentoventimila] fiorini.", .3)],
 [("Per convincere gli esperti, davanti ai testimoni dipinge un nuovo falso.", .3)],
 [("L'accusa di collaborazione cade: nel [1947|millenovecentoquarantasette] un anno per falso. Ma muore poche settimane dopo.", .3)],
 [("La storia completa, di circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
