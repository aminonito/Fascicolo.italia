STYLE = "fascicolo"
CASE = "FASCICOLO N. 040 · L'INVENTORE E I 10 DOLLARI"
TITLE = "L'inventore e i 10 dollari"
CH = ["INTRO", "1 · FIRENZE E IL TEATRO", "2 · L'AVANA", "3 · STATEN ISLAND", "4 · LA VOCE NEL FILO", "5 · LA POVERTÀ", "6 · IL CAVEAT", "7 · I DOCUMENTI SPARITI", "8 · IL BREVETTO DI BELL", "9 · IL PROCESSO", "10 · LA FINE", "11 · IL 2002", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Meucci': 'Meùcci', 'Bell': 'Bel', 'Staten': 'Stèten', 'Island': 'Àiland', 'Clifton': 'Clìfton', 'Grant': 'Grànt', 'Edward': 'Èduard', 'Graham': 'Grèam', 'Alexander': 'Alexànder', 'Tacón': 'Tacòn', 'Wallace': 'Uòllas', 'William': 'Uìlliam', 'Globe': 'Glòub', 'Telephone': 'Tèlefoun', 'Company': 'Càmpani', 'American': 'Amèrican', 'District': 'Dìstrict', 'Telegraph': 'Tèlegraf', 'Western': 'Uèstern', 'Union': 'Iùnion', 'Westfield': 'Uèstfild', 'Bruce': 'Brus', 'Robert': 'Ròbert', 'Beckwith': 'Bècuit', 'Seth': 'Set', 'Pan': 'Pan', 'Electric': 'Elèctric', 'Sound': 'Sàund', 'Wikipedia': 'Uikipèdia', 'IEEE': 'i tripla e', 'AGI': 'àgi', 'CBS': 'ci bi es', 'Physics': 'Fìsics', 'Today': 'Tudèi', 'History': 'Hìstori', 'News': 'Niùs', 'Network': 'Nètuork', 'Morse': 'Mors', 'Samuel': 'Sèmiuel', 'Molteni': 'Moltèni', 'Fossella': 'Fossèlla', 'Mochi': 'Mòchi', 'Esterre': 'Estèrre', 'Pulitzer': 'Pùlitzer', 'Schiavo': 'Schiàvo', 'Reportedly': 'Ripòrtedli', 'allegedly': 'allègedli', 'Manhattan': 'Manhàttan', 'Frediano': 'Frediàno', 'Pergola': 'Pèrgola', 'Catania': 'Catània', 'Bertolino': 'Bertolìno', 'Fascicolo': 'Fascìcolo', 'Focus': 'Fòcus'}
    def pr(q):
        for k_, v_ in PRON.items():
            segs = re.split(r"(\[[^\]]*\])", q)
            q = "".join(g if g.startswith("[") else re.sub(r"\b" + k_ + r"\b([.,:;?!]?)", lambda m: "[" + k_ + m.group(1) + "|" + v_ + m.group(1) + "]", g) for g in segs)
        return q
    parts = re.split(r"(\[[^\]]*\])", text)
    text = "".join(q if q.startswith("[") else pr(q) for q in parts)
    parts = re.split(r"(\[[^\]]*\])", text)
    text = "".join(q if q.startswith("[") else re.sub(r"\b(\d+)\b", lambda m: f"[{m.group(1)}|{num2words(int(m.group(1)), lang='it')}]", q) for q in parts)
    text = re.sub(r"\[([^|\]]*)\|([^\]]*)\]([.,:;?!])", r"[\1\3|\2\3]", text)
    out, cur, depth = [], "", 0
    for k, c in enumerate(text):
        cur += c
        if c == "[": depth += 1
        elif c == "]": depth -= 1
        nxt = text[k + 1] if k + 1 < len(text) else " "
        if depth == 0 and c in ".?:!" and nxt == " ":
            out.append([cur.strip(), .3]); cur = ""
        elif depth == 0 and c == "]" and cur.rstrip("]").endswith((".", "?", ":")) and nxt == " ":
            out.append([cur.strip(), .3]); cur = ""
    if cur.strip(): out.append([cur.strip(), .3])
    out[-1][1] = .6
    return (ch, [tuple(p) for p in out])

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import SC
SCENES_H = [S(ch, t) for ch, t, _ in SC]
SCENES = [p for _, p in SCENES_H]
HEADERS = [CH[h] for h, _ in SCENES_H]

def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
