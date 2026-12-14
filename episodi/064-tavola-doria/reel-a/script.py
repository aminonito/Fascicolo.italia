FORMAT = "reel"
CASE = "FASCICOLO N. 064 · LA TAVOLA SPARITA"
SCENES = [
 [("Un dipinto legato a Leonardo sparisce dall'Italia per settant'anni. Quando lo ritrovano, è di un museo di Tokyo.", .3)],
 [("È la Tavola Doria: la Lotta per lo stendardo, cuore del murale perduto di Leonardo, la Battaglia di Anghiari.", .3)],
 [("Intorno al [1940|millenovecentoquaranta] lo Stato la vincola: non può lasciare l'Italia. Negli anni Sessanta la compra un faccendiere svizzero, e l'opera esce dal paese.", .3)],
 [("Poi Monaco di Baviera e, nel [1992,|millenovecentonovantadue,] un museo di Tokyo, per una cifra mai dichiarata.", .3)],
 [("Nel [2009|duemilanove] i Carabinieri dell'arte la trovano in un caveau in Svizzera.", .3)],
 [("Nel [2012|duemiladodici] l'accordo: il museo la dona all'Italia, e per ventisei anni farà la spola tra Firenze e il Giappone.", .3)],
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
