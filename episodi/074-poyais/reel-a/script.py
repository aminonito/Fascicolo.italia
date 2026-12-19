FORMAT = "reel"
CASE = "FASCICOLO N. 074 · IL PAESE INVENTATO"
SCENES = [
 [("Nel [1822|milleottocentoventidue] un uomo vendette a Londra terre, titoli e banconote di un paese che non esisteva: [Poyais.|Poiàis.]", 0.3)],
 [("Si chiamava Gregor [MacGregor,|Mac Grègor,] ex ufficiale scozzese, e si presentava come principe di questa nazione in America centrale.", 0.3)],
 [("Una guida di oltre trecento pagine descriveva la capitale e fiumi pieni d'oro. Il prestito lanciato a Londra: duecentomila sterline.", 0.3)],
 [("Circa [250|duecentocinquanta] coloni partirono. Sulla costa trovarono solo giungla, nessuna città. Per malattie, almeno [180|centottanta] di loro morirono.", 0.3)],
 [("E lui? Processato in Francia nel [1826,|milleottocentoventisei,] fu assolto. Morì a Caracas da generale, con gli onori militari.", 0.3)],
 [("La storia completa, circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
