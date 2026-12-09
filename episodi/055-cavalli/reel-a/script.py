FORMAT = "reel"
CASE = "FASCICOLO N. 055 · I CAVALLI DI SAN MARCO"
SCENES = [
 [("Quattro cavalli dorati, quasi [900|novecento] chili ciascuno, rubati due volte.", .3)],
 [("Nel [1204|milleduecentoquattro] i crociati e Venezia saccheggiano Costantinopoli: i cavalli lasciano l'ippodromo.", .3)],
 [("Per il viaggio, secondo le ricostruzioni, vengono staccate le teste: i collari nascondono il taglio.", .3)],
 [("Poi salgono su San Marco, a Venezia, per oltre cinque secoli.", .3)],
 [("Nel [1797|millesettecentonovantasette] cade la Repubblica di Venezia e Napoleone li porta a Parigi, su un arco di trionfo.", .3)],
 [("Dopo [Waterloo|Uaterlù] tornano: il [13|tredici] dicembre [1815|milleottocentoquindici] sono di nuovo a Venezia.", .3)],
 [("Oggi fuori ci sono copie: gli originali, rovinati dall'inquinamento, sono al museo dal [1982|millenovecentottantadue].", .3)],
 [("La storia completa è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
