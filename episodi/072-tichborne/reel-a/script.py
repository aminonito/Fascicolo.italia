FORMAT = "reel"
CASE = "FASCICOLO N. 072 · IL PRETENDENTE"
SCENES = [
 [("Una madre riconosce il figlio sparito in mare quasi tredici anni prima. Ma è un macellaio venuto dall'Australia.", 0.3)],
 [("[1854.|milleottocentocinquantaquattro.] [Roger Tichborne,|Ròger Tìciborn,] ricco erede inglese, parte da Rio sulla nave Bella. La nave si trova rovesciata.", 0.3)],
 [("La madre mette annunci con una ricompensa. Dall'Australia, un macellaio risponde: sono io.", 0.3)],
 [("[Roger|Ròger] era magro e parlava francese. Lui arriva a oltre centosettanta chili e il francese non lo sa. Ma a Parigi la madre lo accetta.", 0.3)],
 [("In tribunale mancano il tatuaggio e i ricordi. Il processo penale dura [188|centottantotto] giorni.", 0.3)],
 [("Verdetto: è [Arthur Orton,|Àrtur Òrton,] figlio di un macellaio di Londra. Quattordici anni. Ma sulla sua bara c'è scritto Sir [Roger.|Ròger.]", 0.3)],
 [("Storia completa su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
