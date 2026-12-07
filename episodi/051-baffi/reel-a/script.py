FORMAT = "reel"
CASE = "FASCICOLO N. 051 · L'ATTACCO ALLA BANCA D'ITALIA"
SCENES = [
 [("L'uomo che controllava le banche italiane viene arrestato. Il governatore è incriminato.", .3)],
 [("Roma, [24|ventiquattro] marzo [1979.|millenovecentosettantanove.] Mario [Sarcinelli,|Sarcinèlli,] capo della vigilanza della Banca d'Italia, viene arrestato.", .3)],
 [("Il governatore Paolo [Baffi,|Bàffi,] [67|sessantasette] anni, evita il carcere per l'età. L'accusa: non aver passato ai giudici un rapporto su una banca sarda.", .3)],
 [("Più di cento economisti firmano un appello. In autunno Baffi lascia la Banca.", .3)],
 [("Il giorno [11|undici] giugno [1981|millenovecentottantuno] i due vengono prosciolti da ogni accusa, dopo più di due anni.", .3)],
 [("Baffi parlerà di un complesso politico, affaristico e giudiziario. Mai accertato in tribunale.", .3)],
 [("La storia completa, circa trenta minuti, è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
