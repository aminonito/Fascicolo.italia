FORMAT = "reel"
CASE = "FASCICOLO N. 042 · IL FALSO DI MICHELANGELO"
SCENES = [
 [("A [21|ventun] anni scolpisce una statua che verrà spacciata per antica.", .05), ("Quel ragazzo è Michelangelo.", .3)],
 [("Firenze, [1496.|millequattrocentonovantasei.]", .05), ("Un Cupido di marmo che dorme.", .05), ("Secondo il biografo Condivi, l'idea di invecchiarlo è di un Medici.", .3)],
 [("Un mercante lo porta a Roma e lo vende come antico al cardinale Raffaele Riario.", .3)],
 [("Il cardinale scopre l'inganno e rivuole i soldi.", .05), ("Michelangelo prova a riprendersi la statua: il mercante dice che piuttosto la rompe in cento pezzi.", .3)],
 [("Ma il cardinale non lo denuncia: lo chiama a Roma.", .05), ("Lì nasceranno il Bacco e la Pietà.", .3)],
 [("E il Cupido?", .05), ("Passa a Isabella d'Este, poi a Londra, e probabilmente brucia nel [1698.|milleseicentonovantotto.]", .3)],
 [("La storia completa, di circa trenta minuti, è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
