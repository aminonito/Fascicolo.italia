FORMAT = "reel"
CASE = "FASCICOLO N. 087 · IL DIAMANTE FINTO"
SCENES = [
 [("Una ruspa sfonda il Millennium Dome di Londra per rubare un diamante da duecento milioni di sterline. Ma il diamante era finto.", 0.3)],
 [("Londra, sette novembre [2000,|duemila,] nove e mezza del mattino. Quattro uomini con maschere antigas entrano con la ruspa fino al caveau dei diamanti.", 0.3)],
 [("L'obiettivo è la Millennium Star: duecentotré carati, senza un difetto. Fumogeni, una sparachiodi e una mazza contro il vetro blindato.", 0.3)],
 [("Ma la polizia li seguiva da mesi. Tra gli addetti alle pulizie c'erano agenti armati, e nella teca c'erano solo copie.", 0.3)],
 [("Uno di loro disse: ero a trenta centimetri dal giorno di paga. Condanne fino a diciotto anni, poi ridotte in appello.", 0.3)],
 [("Il fascicolo completo, circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
