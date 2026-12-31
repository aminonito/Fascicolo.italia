FORMAT = "reel"
CASE = "FASCICOLO N. 098 · LA BEFFA DELL'UOMO DI PILTDOWN"
SCENES = [
 [("Per quarantun anni la scienza ha studiato un antenato dell'uomo. Era un cranio umano con la mandibola di un orango.", 0.3)],
 [("[Sussex,|Sàssex,] [1912.|millenovecentododici.] Un avvocato appassionato di fossili, Charles [Dawson,|Dòson,] annuncia l'anello mancante, trovato in una cava di ghiaia.", 0.3)],
 [("A Londra diventa l'uomo dell'alba di [Dawson:|Dòson:] circa cinquecentomila anni.", 0.3)],
 [("Poi un dente, un osso scolpito, un secondo sito segreto. Nel [1916|millenovecentosedici] lui muore, e i ritrovamenti si fermano.", 0.3)],
 [("Nel [1953|millenovecentocinquantatré] tre studiosi rifanno i test: denti limati, ossa colorate. Il cranio è umano, di pochi secoli fa.", 0.3)],
 [("Nel [2016|duemilasedici] il [DNA|di enne a] indica un solo orango del [Borneo.|Bòrneo.] E per lo studio il falsario fu probabilmente uno solo: [Dawson.|Dòson.]", 0.3)],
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
