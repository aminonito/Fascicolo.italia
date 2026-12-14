FORMAT = "reel"
CASE = "FASCICOLO N. 065 · LA NAVE SENZA NESSUNO"
SCENES = [
 [("Una nave trovata intatta in mezzo all'oceano, e nessuno a bordo. Dieci persone sparite.", .3)],
 [("Dicembre [1872,|milleottocentosettantadue,] tra le Azzorre e il Portogallo: il [Dei Gratia|Dèi Gràzia] trova alla deriva la [Mary Celeste.|Mèri Selèst.]", .3)],
 [("Partita da New York con [1.701|millesettecentouno] barili di alcol per Genova. A bordo il capitano, la moglie, la figlia piccola e sette marinai.", .3)],
 [("Mancano la scialuppa, gli strumenti di bordo e i documenti. Restano viveri per sei mesi.", .3)],
 [("A Gibilterra si sospetta un delitto, ma le macchie sulla spada non sono sangue.", .3)],
 [("Nel [2006|duemilasei] un esperimento a Londra mostra che i vapori d'alcol possono esplodere senza fiamme. Forse fuggirono per paura. Nessuna traccia.", .3)],
 [("La storia completa, di circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
