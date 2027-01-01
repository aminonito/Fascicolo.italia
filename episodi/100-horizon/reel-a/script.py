FORMAT = "reel"
CASE = "FASCICOLO N. 100 · IL COMPUTER CHE ACCUSAVA"
SCENES = [
 [("Un computer sbagliava i conti. E per colpa sua quasi mille persone, nel Regno Unito, finirono sotto processo.", 0.3)],
 [("Dal [1999|millenovecentonovantanove] gli uffici postali usano un nuovo sistema, [Horizon.|Oràizon.] E allo sportello compaiono ammanchi che esistono solo sullo schermo.", 0.3)],
 [("L'assistenza risponde: è l'unico ad avere quel problema. L'ammanco va ripianato di tasca propria.", 0.3)],
 [("Poi le Poste li portano in tribunale. Alcuni finiscono in carcere: [Seema Misra,|Sìima Mìsra,] quindici mesi nel [2010.|duemiladieci.]", 0.3)],
 [("Un ex titolare, [Alan Bates,|Àlan Béits,] riunisce gli altri. Nel [2019|duemiladiciannove] un giudice stabilisce: il sistema non era solido.", 0.3)],
 [("Nel [2021|duemilaventuno] trentanove condanne annullate in appello. Nel [2024|duemilaventiquattro] una legge le cancella in blocco.", 0.3)],
 [("La storia completa, circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
