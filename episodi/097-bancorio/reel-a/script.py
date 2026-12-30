FORMAT = "reel"
CASE = "FASCICOLO N. 097 · IL COLPO DEL SECOLO A BUENOS AIRES"
SCENES = [
 [("Ventitré ostaggi, centinaia di agenti fuori. Ma quando entrarono, i rapinatori non c'erano più: solo armi giocattolo e un biglietto.", 0.3)],
 [("[Buenos Aires,|Buénos Àires,] tredici gennaio [2006.|duemilasei.] A mezzogiorno una banda entra in banca, e un uomo in grigio tratta con la polizia.", 0.3)],
 [("Chiede tempo, ordina pizze, e cantano perfino buon compleanno a un ostaggio.", 0.3)],
 [("Intanto svuotano quasi centocinquanta cassette, e verso le quattro spariscono sotto terra, in gommone.", 0.3)],
 [("Alle sette la polizia entra e trova il biglietto: senza armi né rancore, solo soldi, non amori. Bottino stimato: diciannove milioni di dollari.", 0.3)],
 [("Un mese dopo la svolta, secondo molti dalla compagna di uno di loro. Tutti condannati, ma diciassette milioni non sono mai stati trovati.", 0.3)],
 [("La storia completa è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
