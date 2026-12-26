STYLE = "fascicolo"
CASE = "FASCICOLO N. 089 · IL GOYA E LA TV"
TITLE = "Il pensionato che rubò un Goya per la TV gratis"
CH = ['INTRO', '1 · LONDRA, 1961', '2 · IL RITRATTO', "3 · L'ASTA", '4 · I PROTAGONISTI', '5 · IL 21 AGOSTO 1961', '6 · LA SCOPERTA', '7 · LE LETTERE', '8 · QUATTRO ANNI DI MISTERO', '9 · LA SVOLTA', '10 · IL PROCESSO', '11 · DOPO IL PROCESSO', '12 · IL SEGRETO', '13 · LE DOMANDE APERTE', '14 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Kempton Bunton': 'Kèmpton Bàntan', 'Kempton': 'Kèmpton', 'Bunton': 'Bàntan', 'Newcastle': 'Niùcasol', 'National Gallery': 'Nèscional Gàlleri', 'Gallery': 'Gàlleri', 'Wellington': 'Uèllington', 'Charles Wrightsman': 'Ciàrls Ràitsman', 'Wrightsman': 'Ràitsman', 'Wolfson': 'Uùlfson', 'Sir John Witt': 'Ser Gion Uìt', 'Witt': 'Uìt', 'Harold Macmillan': 'Hàrold Macmìllan', 'Royal Society': 'Ròial Sossàieti', 'Royal Academy': 'Ròial Accàdemi', 'Philip Hendy': 'Fìlip Hèndi', 'Hendy': 'Hèndi', 'Dorothy': 'Dòroti', 'Kenneth': 'Kènnet', 'John': 'Gion', 'Jackie': 'Giàcchi', 'New York': 'Niù Iòrc', 'Wikipedia': 'Uikipèdia', 'ArtReview': 'Art Riviù', 'Arts Review': 'Arts Riviù', 'The New World': 'De Niù Uòrld', 'Daily Mirror': 'Dèili Mìrror', 'Mirror': 'Mìrror', 'Lord Robbins': 'Lord Ròbbins', 'James Bond': 'Gèims Bond', 'Bond': 'Bond', 'Ken Adam': 'Ken Èdam', 'Yahoo': 'Iàu', 'Michael Levey': 'Màicol Lìvi', 'Norman Skelhorn': 'Nòrman Skèlhorn', 'Penguin': 'Pènguin', 'Leeds': 'Lids', 'Python': 'Pàiton', 'The Duke': 'De Diùc', 'Sir': 'Ser', 'Ford': 'Ford', 'Salamanca': 'Salamanca', 'Francisco': 'Francisco', 'Goya': 'Goya', 'ISTAT': 'Ìstat', 'Waterloo': 'Uòterlu', 'Kempton Park': 'Kèmpton Parc'}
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
