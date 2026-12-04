STYLE = "fascicolo"
CASE = "FASCICOLO N. 044 · L'ORO D'ITALIA"
TITLE = "Il governatore e l'oro d'Italia"
CH = ["INTRO", "1 · L'ORO DELLA BANCA", "2 · IL GOVERNATORE", "3 · L'8 SETTEMBRE", "4 · IL MURO", "5 · IL TRENO PER MILANO", "6 · FORTEZZA", "7 · VERSO NORD", "8 · ROMA LIBERATA", "9 · IL PROCESSO", "10 · AMNISTIA E CASSAZIONE", "11 · IL RITORNO DELL'ORO", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    text = text.replace("Pontificia Accademia", "Pontificia Accademia")
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'AP': 'a pi', 'MF': 'emme effe', 'Deseret': 'Dèseret', 'News': 'Niùs', 'Koch': 'Koch', 'Franzensfeste': 'Frànzensfeste', 'Rudolf': 'Rùdolf', 'Rahn': 'Ràn', 'Stringher': 'Strìngher', 'Wikipedia': 'Uikipèdia', 'Pool': 'Pùl', 'Fascicolo': 'Fascìcolo', 'Reich': 'Ràich', 'Lepri': 'Lèpri', 'Mazzolini': 'Mazzolìni', 'Giampietro': 'Giampiètro', 'Intelisano': 'Intelisàno', 'Introna': 'Intròna', 'Azzolini': 'Azzolìni', 'Nitti': 'Nìtti', 'Coeli': 'Cèli', 'Viminale': 'Viminàle'}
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
