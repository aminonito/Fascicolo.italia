STYLE = "fascicolo"
CASE = "FASCICOLO N. 042 · IL FALSO DI MICHELANGELO"
TITLE = "Il falso di un ragazzo di 21 anni"
CH = ["INTRO", "1 · FIRENZE, 1495", "2 · IL RAGAZZO", "3 · I PROTAGONISTI", "4 · IL PIANO", "5 · LA VENDITA", "6 · LA SCOPERTA", "7 · LA SVOLTA", "8 · IL CONTO", "9 · IL VIAGGIO", "10 · DA MANTOVA A LONDRA", "11 · L'INCENDIO", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    text = text.replace("Encyclopedia.com", "[Encyclopedia.com|Enciclopìdia punto com]").replace("artnet", "[artnet|àrtnet]")
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Whitehall': 'Uàitol', 'Atlas': 'Àtlas', 'Obscura': 'Obscùra', 'The': 'De', 'Art': 'Art', 'Newspaper': 'Niùspeiper', 'Bulletin': 'Bùlletin', 'DailyArt': 'Dèili Art', 'Magazine': 'Màgazin', 'Futility': 'Fiutìliti', 'Closet': 'Clòset', 'Vintage': 'Vìntag', 'News': 'Niùs', 'History': 'Hìstori', 'of': 'of', 'Hoaxes': 'Hòcses', 'Museum': 'Miusìam', 'Colby': 'Còlbi', 'College': 'Còlleg', 'Charney': 'Ciàrni', 'Noah': 'Nòa', 'Norton': 'Nòrton', 'Paul': 'Pòl', 'Ruth': 'Rut', 'Rubinstein': 'Rùbinstain', 'Lynn': 'Lin', 'Catterson': 'Càtterson', 'Smarthistory': 'Smart hìstori', 'Royal': 'Ròial', 'Academy': 'Akàdemi', 'Historic': 'Istòric', 'Palaces': 'Pàlases', 'MoneyWeek': 'Mani uìk', 'Banqueting': 'Bènkuetin', 'House': 'Haus', 'Hampton': 'Hèmpton', 'Court': 'Cort', 'John': 'Gion', 'Evelyn': 'Ìvlin', 'Holbein': 'Hòlbain', 'Nys': 'Nis', 'Daniel': 'Dàniel', 'Wikipedia': 'Uikipèdia', 'National': 'Nèscional', 'Gallery': 'Gàlleri', 'Washington': 'Uòscington', 'Bazzanti': 'Bazzanti', 'Fascicolo': 'Fascìcolo', 'Medici': 'Mèdici', 'Riario': 'Riàrio', 'Galli': 'Galli', 'Giovio': 'Giòvio', 'Pierfrancesco': 'Pierfrancesco', 'Guidobaldo': 'Guidobaldo', 'Bertoldo': 'Bertoldo', 'Prassitele': 'Prassìtele', 'Popolano': 'Popolano', 'family': 'fèmili'}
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
