FORMAT = "reel"
CASE = "FASCICOLO N. 052 · LA FILIALE DI ATLANTA"
SCENES = [
 [("Una piccola filiale di una banca italiana, la Banca Nazionale del Lavoro, presta all'Iraq più di quattro miliardi di dollari.", .3)],
 [("Siamo ad [Atlanta,|Atlànta,] negli Stati Uniti, dal [1985|millenovecentottantacinque] al [1989.|millenovecentottantanove.]", .3)],
 [("Secondo l'accusa americana, molti di quei prestiti non compaiono nei conti ufficiali.", .3)],
 [("Il [4|quattro] agosto [1989,|millenovecentottantanove,] dopo la segnalazione di due dipendenti, gli agenti federali entrano nella filiale.", .3)],
 [("Roma dice di non sapere nulla. Il direttore, Christopher [Drogoul,|Drogùl,] rischia in teoria [390|trecentonovanta] anni.", .3)],
 [("Alla fine si dichiara colpevole di tre reati: [37|trentasette] mesi di carcere. Se Roma sapesse, nessun tribunale lo ha mai stabilito.", .3)],
 [("La storia completa, trenta minuti, è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
