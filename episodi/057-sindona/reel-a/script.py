FORMAT = "reel"
CASE = "FASCICOLO N. 057 · IL CASO SINDONA"
SCENES = [
 [("Il [2|due] agosto [1979|millenovecentosettantanove] un banchiere sparisce da [New|Niù] [York.|Iòrc.] Lettere e telefonate dicono: è stato rapito da estremisti.", .3)],
 [("È Michele [Sindona,|Sindòna,] nato a [Patti,|Pàtti,] in Sicilia. Lo chiamavano il salvatore della lira.", .3)],
 [("Ma nel [1974|millenovecentosettantaquattro] il suo impero crolla. Fallisce la [Franklin|Frànklin] [National|Nèscional] [Bank,|Benk,] una delle venti banche più grandi del paese.", .3)],
 [("E il rapimento? Non c'è mai stato. Con un passaporto falso vola a Vienna, passa per la Grecia e arriva in Sicilia.", .3)],
 [("Per rendere credibile la storia si fa ferire a una gamba. Il [16|sedici] ottobre ricompare a [New|Niù] [York,|Iòrc,] settantacinque giorni dopo.", .3)],
 [("Negli Stati Uniti viene condannato a venticinque anni.", .3)],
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
