FORMAT = "reel"
CASE = "FASCICOLO N. 068 · IL TRENO SVUOTATO IN 15 MINUTI"
SCENES = [
 [("Quindici uomini svuotano un treno postale in un quarto d'ora: [2,6|due virgola sei] milioni di sterline. Li tradirà una partita a Monopoli.", 0.3)],
 [('[8|Otto] agosto [1963,|millenovecentosessantatré,] le tre di notte. Il treno postale da Glasgow a Londra si ferma a un segnale rosso. Ma è finto.', 0.3)],
 [('A volto coperto, la banda porta via [120|centoventi] sacchi di banconote. Il macchinista viene aggredito e ferito.', 0.3)],
 [('Poi si nascondono in una fattoria. E giocano a Monopoli, con banconote vere.', 0.3)],
 [('Ma lasciano impronte sul gioco e su una bottiglia di salsa. Cinque giorni dopo la polizia trova la fattoria.', 0.3)],
 [("Sette uomini prendono trent'anni. Uno, Ronnie Biggs, evade e resta latitante per oltre trent'anni.", 0.3)],
 [('La storia completa, circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.', 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
