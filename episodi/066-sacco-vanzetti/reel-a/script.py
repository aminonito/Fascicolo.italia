FORMAT = "reel"
CASE = "FASCICOLO N. 066 · IL PESCIVENDOLO E IL CALZOLAIO"
SCENES = [
 [("Un pescivendolo e un calzolaio, condannati a morte in America. Cinquant'anni dopo lo Stato ammette: processo ingiusto.", .3)],
 [("[Massachusetts,|Massaciùsets,] [1920.|millenovecentoventi.] Rapina in un calzaturificio, due vittime. Si cercano anarchici italiani.", .3)],
 [("Nicola [Sacco|Sàcco] e Bartolomeo [Vanzetti,|Vanzètti,] arrestati su un tram, mentono. Per paura, diranno: sono anarchici.", .3)],
 [("Testimoni incerti, un berretto troppo piccolo, un proiettile conteso, alibi respinti.", .3)],
 [("Nel [1925|millenovecentoventicinque] un altro detenuto confessa. Il giudice: non è credibile.", .3)],
 [("Giustiziati nel [1927.|millenovecentoventisette.] Nel [1977|millenovecentosettantasette] un proclama: processo segnato dal pregiudizio. La colpa? Ancora discussa.", .3)],
 [("La storia completa è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
