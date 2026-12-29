FORMAT = "reel"
CASE = "FASCICOLO N. 094 · IL MISTERO DI LOUIS LE PRINCE"
SCENES = [
 [("Nel [1888,|milleottocentottantotto,] in un giardino di [Leeds,|Lìds,] un francese gira un film di due secondi. È il più antico che ci sia rimasto.", 0.3)],
 [("Si chiama [Louis Le Prince.|Luì Le Prèns.] Anni prima di [Edison|Èdison] e dei fratelli [Lumière,|Lumièr,] la sua cinepresa riprende la vita in movimento.", 0.3)],
 [("Nel settembre del [1890|milleottocentonovanta] deve presentarla a New York. Prima, va a trovare il fratello a Digione.", 0.3)],
 [("Il sedici settembre il fratello lo accompagna in stazione, per il treno di Parigi. A Parigi, [Louis|Luì] non arriverà mai.", 0.3)],
 [("Né lui, né i suoi bagagli verranno mai ritrovati. Lo cercano la polizia francese e [Scotland Yard.|Scòtland Iàrd.] Niente.", 0.3)],
 [("La moglie sospetterà di [Edison,|Èdison,] senza nessuna prova. Altri pensano ai soldi, o al fratello. Il caso non è mai stato risolto.", 0.3)],
 [("La storia completa, di circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
