FORMAT = "reel"
CASE = "FASCICOLO N. 103 · LA MAPPA DI VINLAND"
SCENES = [
 [("Una mappa «del Quattrocento» con l'America prima di Colombo. Ma l'inchiostro era del Novecento.", 0.3)],
 [("È la mappa di [Vinland:|Vìnland:] a ovest della Groenlandia c'è un'isola, la terra dei vichinghi.", 0.3)],
 [("Nel [1957|millenovecentocinquantasette] il [British Museum|Britisc Miùsium] la rifiuta. Poi un miliardario la compra e la regala all'università di [Yale.|Ièil.]", 0.3)],
 [("L'annuncio arriva l'undici ottobre [1965,|millenovecentosessantacinque,] il giorno prima del [Columbus Day.|Colàmbus Dèi.]", 0.3)],
 [("Nel [1973|millenovecentosettantatré] un laboratorio trova nell'inchiostro l'anatasio, un pigmento al titanio degli anni Venti.", 0.3)],
 [("Nel [2021|duemilaventuno] [Yale|Ièil] analizza tutta la mappa: il titanio è in ogni linea. È un falso. E il falsario non ha un nome.", 0.3)],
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
