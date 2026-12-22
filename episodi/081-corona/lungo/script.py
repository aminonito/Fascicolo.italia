STYLE = "fascicolo"
CASE = "FASCICOLO N. 081 · I GIOIELLI DEL CASTELLO"
TITLE = "La cassaforte che non passava dalla porta: 394 gemme sparite dal castello di Dublino"
CH = ["INTRO", "1 · DUBLINO 1907", "2 · I GIOIELLI", "3 · I PROTAGONISTI", "4 · LA CASSAFORTE E LE CHIAVI", "5 · LE SETTIMANE PRIMA", "6 · 6 LUGLIO 1907", "7 · IL RE E LO SCANDALO", "8 · L'INDAGINE", "9 · LA COMMISSIONE", "10 · COSA È SUCCESSO DOPO", "11 · LE TEORIE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Arthur Vicars': 'Àrtur Vìcars', 'Vicars': 'Vìcars', 'Francis Shackleton': 'Frànsis Sciàkleton', 'Ernest Shackleton': 'Èrnest Sciàkleton', 'Shackleton': 'Sciàkleton', 'Pierce Gun Mahony': 'Pìrs Gan Màhoni', 'Bennett-Goldney': 'Bènnet Gòldni', 'Francis': 'Frànsis', 'Athlone': 'Atlòn', 'Stivey': 'Stàivi', 'Farrell': 'Fèrrel', 'John Kane': 'Gion Kèin', 'Kane': 'Kèin', 'Scotland Yard': 'Scòtland Iàrd', 'Bedford Tower': 'Bèdford Tàuer', 'Bedford': 'Bèdford', 'Bermingham Tower': 'Bèrmingam Tàuer', 'Bermingham': 'Bèrmingam', 'Aberdeen': 'Àberdin', 'Herbert Park': 'Hèrbert Park', 'Castletown': 'Càsseltaun', 'Leamington': 'Lèmington', 'Ulster': 'Àlster', 'John Hodgson': 'Gion Hògson', 'Hodgson': 'Hògson', 'Northumberland': 'Nortàmberland', 'West and Son': 'Uèst end Son', 'Tim Healy': 'Tim Hìli', 'Healy': 'Hìli', 'Laurence Ginnell': 'Lòrens Ghinnèl', 'Ginnell': 'Ghinnèl', 'William Cosgrave': 'Uìliam Còsgreiv', 'Cosgrave': 'Còsgreiv', 'Arthur Conan Doyle': 'Àrtur Cònan Dòil', 'Conan Doyle': 'Cònan Dòil', 'Doyle': 'Dòil', 'Sherlock Holmes': 'Shèrlock Hòlms', 'Bruce-Partington': 'Brus Pàrtington', 'Home Rule': 'Hòum Rùl', 'Kerry': 'Kèrri', 'Cork': 'Kork', 'Giarrettiera': 'Giarrettièra', 'YouTube': 'Iutùb'}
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
