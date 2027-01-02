FORMAT = "reel"
CASE = "FASCICOLO N. 102 · LA STANZA D'AMBRA SPARITA"
SCENES = [
 [("Una stanza fatta con circa sei tonnellate d'ambra. Nel [1941|millenovecentoquarantuno] viene smontata in trentasei ore, e nessuno l'ha più vista.", 0.3)],
 [("È la Camera d'ambra, nata in Prussia e regalata nel [1716|millesettecentosedici] a Pietro il Grande.", 0.3)],
 [("Finisce in un palazzo vicino a San Pietroburgo, tra specchi, oro e mosaici italiani.", 0.3)],
 [("Nel [1941|millenovecentoquarantuno] i soldati tedeschi la smontano, la chiudono in casse e la portano a [Königsberg.|Kònigsberg.]", 0.3)],
 [("Nel [1945|millenovecentoquarantacinque] la città cade e la stanza sparisce. Bruciata, nascosta, affondata? Le versioni non coincidono.", 0.3)],
 [("Nel [1997|millenovecentonovantasette] a Brema la polizia ritrova uno dei quattro mosaici. Nel [2003|duemilatré] viene inaugurata una copia.", 0.3)],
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
