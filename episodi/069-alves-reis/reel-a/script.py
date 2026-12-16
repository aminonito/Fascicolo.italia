FORMAT = "reel"
CASE = "FASCICOLO N. 069 · 200.000 BANCONOTE VERE"
SCENES = [
 [("Nel [1925|millenovecentoventicinque] un uomo si fa stampare [200.000|duecentomila] banconote. Non sono copie: le stampa la tipografia della banca centrale.", 0.3)],
 [("È [Alves Reis|Àlves Rèis], portoghese, con un diploma falso e un arresto alle spalle. In cella studia le banconote del Portogallo.", 0.3)],
 [("Con un contratto falso convince la tipografia di Londra. Biglietti da [500|cinquecento] escudos: [100|cento] milioni.", 0.3)],
 [("[Reis|Rèis] apre perfino una banca, e si compra un palazzo.", 0.3)],
 [("Ma quei numeri di serie esistono già. A dicembre spuntano due banconote identiche: la truffa crolla.", 0.3)],
 [("Nel [1930|millenovecentotrenta] [Reis|Rèis] viene condannato. E la banca fa causa alla tipografia, e vince.", 0.3)],
 [("La storia completa, trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
