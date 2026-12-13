FORMAT = "reel"
CASE = "FASCICOLO N. 062 · LA TORRE EIFFEL VENDUTA"
SCENES = [
 [("Nel [1925|millenovecentoventicinque] un uomo vendette la Torre [Eiffel.|Èiffel.] Come ferro vecchio.", .3)],
 [("Si fa chiamare conte. È [Victor Lustig,|Victor Lùstig,] truffatore con decine di nomi falsi.", .3)],
 [("A Parigi legge che la torre costa troppo da mantenere. E si inventa un incarico: vicedirettore del ministero delle Poste.", .3)],
 [("In un albergo di lusso convoca cinque rottamai. La torre va demolita, dice: settemila tonnellate di ferro. Ma è un segreto.", .3)],
 [("Uno ci crede: [André Poisson.|Andrè Puassòn.] Paga, e aggiunge pure una bustarella. [Lustig|Lùstig] scappa in Austria. Per la vergogna, nessuna denuncia.", .3)],
 [("Ci riprova, viene scoperto e fugge in America. Finirà ad [Alcatraz,|Àlcatraz,] ma per le banconote false.", .3)],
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
