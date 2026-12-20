STYLE = "fascicolo"
CASE = "FASCICOLO N. 077 · IL CONTO 88888"
TITLE = "Il ragazzo di 28 anni che fece fallire la banca della regina"
CH = ["INTRO", "1 · LA BANCA DELLA REGINA", "2 · I PROTAGONISTI", "3 · SINGAPORE, 1992", "4 · IL CONTO 88888", "5 · IL CAMPIONE", "6 · LA SCOMMESSA SULLA CALMA", "7 · KOBE", "8 · LA FUGA", "9 · IL CROLLO", "10 · FRANCOFORTE E IL PROCESSO", "11 · DOPO", "12 · DOMANDE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Nicholas Leeson': 'Nìcolas Lìson', 'Nick Leeson': 'Nic Lìson', 'Leeson': 'Lìson', 'Nick': 'Nic', 'Francis Baring': 'Frànsis Bèring', 'Barings': 'Bèrings', 'Baring': 'Bèring', 'Lisa Sims': 'Lìsa Sims', 'Watford': 'Uòtford', 'Coutts': 'Cuts', 'Morgan Stanley': 'Mòrgan Stènli', 'back office': 'bèc òffis', 'front office': 'frònt òffis', 'futures': 'fiùciars', 'future': 'fiùciar', 'SIMEX': 'Sìmex', 'Nikkei': 'Nikkèi', 'Kobe': 'Kòbe', 'Hanshin': 'Hànshin', 'Kuala Lumpur': 'Kuàla Lumpùr', 'Changi': 'Cìangi', 'Galway United': 'Gòluei Iunàited', 'Galway': 'Gòluei', 'Ewan McGregor': 'Iùan Mac Grègor', 'Rogue Trader': 'Ròg Trèider', 'rogue trader': 'ròg trèider', 'straddle': 'stràddol', 'ING': 'I N G', 'Louisiana': 'Luisiàna', "I'm sorry": 'àim sòrri'}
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
