FORMAT = "reel"
CASE = "FASCICOLO N. 076 · L'UOMO SBAGLIATO DI LONDRA"
SCENES = [
 [("Londra, [1895.|milleottocentonovantacinque.] Dieci donne giurano che quest'uomo è il truffatore che le ha derubate. Ma è l'uomo sbagliato.", 0.3)],
 [("Si chiama [Adolf Beck,|Àdolf Bek,] è un uomo d'affari norvegese. Somiglia al vero truffatore, il finto [Lord Willoughby.|Lord Uìlobi.]", 0.3)],
 [("[Beck|Bek] dice di poter provare che nel [1877|milleottocentosettantasette] era in Sud America. Ma il giudice non fa discutere quella prova. Condanna: sette anni di lavori forzati.", 0.3)],
 [("Nel [1904|millenovecentoquattro] viene condannato di nuovo. Poco dopo, a un banco dei pegni, la polizia ferma il suo sosia: il vero truffatore.", 0.3)],
 [("[Beck|Bek] riceve la grazia. E nel [1907|millenovecentosette], anche per il suo caso, nasce la corte d'appello penale.", 0.3)],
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
