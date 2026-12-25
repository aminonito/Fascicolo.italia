FORMAT = "reel"
CASE = "FASCICOLO N. 086 · IL LIBRO NEL GARAGE"
SCENES = [
 [("Un libro di oltre ottocentocinquanta anni sparisce da una cattedrale. Un anno dopo lo ritrovano in un garage, avvolto nei giornali.", 0.3)],
 [("Santiago di Compostela, luglio [2011.|duemilaundici.] Dall'archivio scompare il Codice Callistino: la prima guida dei pellegrini del Cammino.", 0.3)],
 [("Nessuna porta forzata. Per un anno la polizia segue tante piste: un collezionista, un furto su commissione, una vendetta.", 0.3)],
 [("La svolta: un ex elettricista della cattedrale, che ci aveva lavorato per circa venticinque anni. Nel suo garage, il codice. Nelle sue case, oltre un milione di euro in contanti.", 0.3)],
 [("Per i giudici, per anni aveva preso anche i soldi della cattedrale, e segnava tutto in una specie di diario. Condanna in primo grado: dieci anni.", 0.3)],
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
