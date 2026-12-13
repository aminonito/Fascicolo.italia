FORMAT = "reel"
CASE = "FASCICOLO N. 063 · IL COLPO DALLE FOGNE"
SCENES = [
 [("Un fotografo di Nizza svuotò trecentosettantuno cassette di sicurezza di una banca. Ci arrivò dalle fogne.", .3)],
 [("Luglio [1976.|millenovecentosettantasei.] Per mesi, di notte, una banda scava un tunnel di circa otto metri fino al caveau della [Société Générale.|Società Generàl.]", .3)],
 [("In un lungo weekend aprono le cassette e portano via contanti, oro e gioielli: circa quarantasei milioni di franchi.", .3)],
 [("Sul muro lasciano una frase: senza armi, senza odio, senza violenza. Il bottino non sarà mai ritrovato.", .3)],
 [("A ottobre arrestano [Albert Spaggiari,|Albèr Spaggiàri,] ex paracadutista. Ammette di aver ideato il colpo.", .3)],
 [("A marzo salta dalla finestra del giudice, atterra su un'auto parcheggiata e fugge in moto. Mai più preso.", .3)],
 [("La storia completa, circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
