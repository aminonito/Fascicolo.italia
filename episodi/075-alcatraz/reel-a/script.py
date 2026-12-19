FORMAT = "reel"
CASE = "FASCICOLO N. 075 · SPARITI DA ALCATRAZ"
SCENES = [
 [("Nel [1962|millenovecentosessantadue] tre detenuti sparirono da Alcatraz. Nei letti, le guardie trovarono teste finte con capelli veri.", 0.3)],
 [("Per mesi Frank Morris e i fratelli John e Clarence [Anglin|Ànglin] allargarono le aperture di ventilazione delle celle, con cucchiai e un trapano fatto con un motore di aspirapolvere.", 0.3)],
 [("Nella notte dell'undici giugno salirono sul tetto, scesero fino alla riva e misero in acqua una zattera fatta con oltre cinquanta impermeabili.", 0.3)],
 [("La mattina dopo, alla conta, una testa finta rotolò sul pavimento. Nella baia: una pagaia, giubbotti e lettere. Di loro, nessuna traccia.", 0.3)],
 [("L'FBI chiuse il caso nel [1979:|millenovecentosettantanove:] probabilmente annegati. Ma nessuno dei tre è mai stato ritrovato.", 0.3)],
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
