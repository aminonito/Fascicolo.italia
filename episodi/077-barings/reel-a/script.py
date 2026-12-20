FORMAT = "reel"
CASE = "FASCICOLO N. 077 · IL CONTO 88888"
SCENES = [
 [("Un ragazzo di [28|ventotto] anni fa fallire una banca di [233|duecentotrentatré] anni.", 0.3)],
 [("Si chiama [Nick Leeson.|Nic Lìson.] Nel [1992|millenovecentonovantadue] la [Barings|Bèrings] lo manda a Singapore: opera e si controlla da solo.", 0.3)],
 [("Nasconde le perdite nel conto [88888.|otto otto otto otto otto.] A fine [1994|millenovecentonovantaquattro] il buco è di [208|duecentootto] milioni di sterline. Londra lo crede un campione.", 0.3)],
 [("Il [17|diciassette] gennaio [1995|millenovecentonovantacinque] il terremoto di [Kobe|Kòbe] fa scendere la borsa di Tokyo. Lui raddoppia.", 0.3)],
 [("Il [23|ventitré] febbraio fugge e lascia un biglietto: mi dispiace. Perdite: [827|ottocentoventisette] milioni di sterline. La banca viene venduta per una sterlina. Preso a Francoforte, avrà sei anni e mezzo.", 0.3)],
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
