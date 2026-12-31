FORMAT = "reel"
CASE = "FASCICOLO N. 099 · IL CAMERIERE CHE RUBAVA NEI MUSEI"
SCENES = [
 [("Un cameriere ha rubato [239|duecentotrentanove] opere d'arte dai musei d'Europa. Non le vendeva: le teneva in camera sua.", 0.3)],
 [("Alsazia, anni Novanta. [Stéphane Breitwieser|Stefàn Bràitvìser] visita piccoli musei di provincia, di giorno, in orario di visita. Secondo le cronache, la compagna fa da palo.", 0.3)],
 [("In sette anni, circa [170|centosettanta] furti in sette paesi: [Cranach,|Cranàc,] [Brueghel,|Bròighel,] [Watteau.|Vattò.] Tutto appeso in casa della madre.", 0.3)],
 [("Novembre [2001,|duemilauno,] Lucerna. Torna nel museo dove due giorni prima era sparito un corno antico. Lo riconoscono: arrestato.", 0.3)],
 [("Ma la madre fa sparire tutto: quadri distrutti, oggetti nel canale. Circa sessanta dipinti perduti per sempre.", 0.3)],
 [("Condannato in Svizzera e Francia, nel [2019|duemiladiciannove] è fermato di nuovo.", 0.3)],
 [("La storia completa, di circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
