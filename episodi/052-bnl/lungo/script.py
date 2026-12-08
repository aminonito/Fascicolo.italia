STYLE = "fascicolo"
CASE = "FASCICOLO N. 052 · LA FILIALE DI ATLANTA"
TITLE = "Il direttore di una piccola filiale che prestò oltre 4 miliardi di dollari all'Iraq"
CH = ["INTRO", "1 · GUERRA, PETROLIO E RISO", "2 · LA BANCA DEL LAVORO", "3 · IL DIRETTORE", "4 · LEZIONE DI BANCA", "5 · I PRESTITI", "6 · FUORI DAI CONTI", "7 · 4 AGOSTO 1989", "8 · ROMA", "9 · L'IRAQ NON PAGA", "10 · IL PROCESSO", "11 · DOPO", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Drogoul': 'Drogùl', 'Atlanta': 'Atlànta', 'Shoob': 'Sciùb', 'Lacey': 'Lèisi', 'Tidwell': 'Tìduel', 'Gonzalez': 'Gonzàles', 'Carli': 'Càrli', 'Carta': 'Càrta', 'Riva': 'Rìva', 'Luzzatti': 'Luzzàtti', 'Baghdad': 'Bàgdad', 'Kuwait': 'Kuèit', 'Iraq': 'Iràk', 'Iran': 'Iràn', 'Paribas': 'Paribà', 'BNP': 'bi enne pi', 'BNL': 'bi enne èlle', 'CIA': 'cìa', 'INA': 'ìna', 'INPS': 'ìnps', 'Federal': 'Fèderal', 'Reserve': 'Risèrv', 'Commodity': 'Commòditi', 'Credit': 'Crèdit', 'Corporation': 'Corporèiscion', 'Time': 'Tàim', 'American': 'Amèrican', 'Banker': 'Bènker', 'Newsweek': 'Niùsuik', 'Wikipedia': 'Uikipèdia', 'Christopher': 'Crìstofer', 'Henry': 'Ènri', 'Marvin': 'Màrvin', 'Frederick': 'Frèderik', 'Ernest': 'Èrnest', 'Georgia': 'Giòrgia', 'Veneto': 'Vèneto', 'Gianuario': 'Gianuàrio', 'Massimo': 'Màssimo', 'Guido': 'Guìdo', 'Luigi': 'Luìgi', 'York': 'Iork', 'Chicago': 'Scicàgo', 'Miami': 'Maiàmi', 'Los': 'Los', 'Angeles': 'Ènggeles', 'Institute': 'Ìnstitiut', 'Science': 'Sàiens', 'International': 'Internèscional', 'Security': 'Sechiùriti', 'Washington': 'Uòscington', 'Golfo': 'Gólfo', 'Senato': 'Senàto', 'Tesoro': 'Tesòro', 'Atlanta,': 'Atlànta,', 'FBI': 'effe bi ài'}
    def pr(q):
        for k_, v_ in PRON.items():
            segs = re.split(r"(\[[^\]]*\])", q)
            q = "".join(g if g.startswith("[") else re.sub(r"(?<!['’])\b" + re.escape(k_) + r"(?![\w'])([.,:;?!]?)", lambda m: "[" + k_ + m.group(1) + "|" + v_ + m.group(1) + "]", g) for g in segs)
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
