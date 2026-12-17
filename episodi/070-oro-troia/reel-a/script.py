FORMAT = "reel"
CASE = "FASCICOLO N. 070 · L'ORO DI TROIA"
SCENES = [
 [("Nel [1873|milleottocentosettantatré] un ricco mercante scava una collina in Turchia e trova un tesoro d'oro. Lo chiama il tesoro di Priamo, il re di Troia.", 0.3)],
 [("È [Heinrich Schliemann|Àinrich Shlìman]. Il permesso dice: una parte spetta allo Stato ottomano. Lui invece porta via tutto, di nascosto, in Grecia.", 0.3)],
 [("Finisce in tribunale, ad Atene: lui paga, e si tiene il tesoro.", 0.3)],
 [("Il paradosso? Quell'oro è più antico di Priamo di oltre mille anni.", 0.3)],
 [("Nel [1881|milleottocentottantuno] lo regala a Berlino. Nel [1945,|millenovecentoquarantacinque,] da un bunker vicino allo zoo, finisce all'Armata Rossa.", 0.3)],
 [("Per mezzo secolo Mosca tace. Nel [1996|millenovecentonovantasei] il diadema ricompare al museo [Puškin|Pùshkin]. Ed è ancora conteso.", 0.3)],
 [("La storia completa, di circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
