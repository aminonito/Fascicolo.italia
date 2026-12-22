FORMAT = "reel"
CASE = "FASCICOLO N. 080 · I DIARI CHE NON ERANO"
SCENES = [
 [("Un editore pagò circa nove milioni e trecentomila marchi per una sessantina di diari di Hitler, scritti a mano da un venditore di cimeli.", 0.3)],
 [("[1981.|Millenovecentottantuno.] Un reporter giura: i quaderni sono scampati a un aereo caduto nel [1945,|millenovecentoquarantacinque,] vicino a Dresda.", 0.3)],
 [("Il falsario, Konrad [Kujau,|Kùiau,] copia da un libro di discorsi e sulle copertine incolla le iniziali sbagliate: [F H|effe acca] invece di [A H.|a acca.]", 0.3)],
 [("Il [25|venticinque] aprile [1983|millenovecentottantatré] esce lo scoop. Il [6|sei] maggio l'Archivio federale lo smentisce: i materiali sono del dopoguerra.", 0.3)],
 [("Nel [1985|millenovecentottantacinque] [Kujau|Kùiau] prende quattro anni e sei mesi, il reporter quattro anni e otto mesi. Oltre cinque milioni di marchi spariti.", 0.3)],
 [("Tutta la storia, trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
