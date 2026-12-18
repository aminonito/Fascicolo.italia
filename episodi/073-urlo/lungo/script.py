STYLE = "fascicolo"
CASE = "FASCICOLO N. 073 · IL FURTO DELL'URLO"
TITLE = "Il quadro rubato in 50 secondi e il biglietto «grazie per la scarsa sorveglianza»"
CH = ["INTRO", "1 · L'EPOCA", "2 · I PROTAGONISTI", "3 · IL PRECEDENTE", "4 · IL GIORNO X", "5 · LA SCOPERTA", "6 · L'INDAGINE", "7 · LA SVOLTA", "8 · IL PROCESSO", "9 · DOPO IL FURTO", "10 · LE DOMANDE APERTE", "11 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Munch': 'Munk', 'Edvard': 'Èdvard', 'Lillehammer': 'Lillehàmmer', 'Pål Enger': 'Pol Ènger', 'Enger': 'Ènger', 'Charley Hill': 'Ciàrli Hil', 'Charles Hill': 'Ciàrls Hil', 'Hill': 'Hil', 'Chris Roberts': 'Kris Ròberts', 'Scotland Yard': 'Scòtland Iàrd', 'Los Angeles': 'Los Ènggeles', 'Cambridge': 'Kèimbrig', 'Washington': 'Uòscington', 'Plaza Hotel': 'Plàza Otèl', 'Plaza': 'Plàza', 'Leon Black': 'Lìon Blèk', 'New York': 'Niu Iòrk', 'Kristiania': 'Kristiània', 'Interpol': 'Interpòl', 'Madonna': 'Madonna'}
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
