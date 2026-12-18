FORMAT = "reel"
CASE = "FASCICOLO N. 073 · IL FURTO DELL'URLO"
SCENES = [
 [("Due uomini, una scala e circa cinquanta secondi: così sparisce uno dei quadri più famosi del mondo, L'Urlo di [Munch.|Munk.]", 0.3)],
 [("Oslo, 12 febbraio [1994,|millenovecentonovantaquattro,] il giorno in cui si aprono le Olimpiadi: una scala viene appoggiata alla Galleria Nazionale.", 0.3)],
 [("Una finestra rotta, il filo tagliato, il quadro portato via. Sul posto resta un biglietto: mille grazie per la scarsa sorveglianza.", 0.3)],
 [("Poi arriva una richiesta di riscatto: un milione di dollari. La risposta è no.", 0.3)],
 [("Un agente di Scotland Yard si finge compratore per un museo americano. Il 7 maggio il quadro torna, intatto.", 0.3)],
 [("Nel [1996|millenovecentonovantasei] il tribunale di Oslo condanna quattro uomini. Ma nel [2004|duemilaquattro] un'altra versione dell'Urlo sparirà.", 0.3)],
 [("Storia completa, trenta minuti, su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
