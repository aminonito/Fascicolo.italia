FORMAT = "reel"
CASE = "FASCICOLO N. 092 · LA RAPINA ALLA RADIO"
SCENES = [
 [("Londra, settembre [1971.|millenovecentosettantuno.] Un radioamatore accende la radio e sente una rapina in banca. In diretta.", 0.3)],
 [("Voci di uomini alle [walkie-talkie|uòki tòki] parlano di soldi da dividere. Una vedetta, su un tetto, vuole andarsene.", 0.3)],
 [("Lui registra tutto e chiama la polizia. Ma quale banca? Gli agenti ne controllano settecentocinquanta.", 0.3)],
 [("Domenica pomeriggio arrivano alla [Lloyds|Lòids] di [Baker Street,|Bèiker Strit,] la strada di [Sherlock Holmes.|Shèrlock Hòlms.] Il caveau è chiuso a tempo fino a lunedì. E la banda è ancora dentro.", 0.3)],
 [("Lunedì la scoperta: un tunnel di dodici metri da un negozio di borse, e circa duecentosessanta cassette svuotate.", 0.3)],
 [("Nel [1973|millenovecentosettantatré] quattro uomini vengono condannati. Gran parte del bottino non è mai stata ritrovata.", 0.3)],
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
