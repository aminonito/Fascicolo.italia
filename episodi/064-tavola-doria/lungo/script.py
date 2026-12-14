STYLE = "fascicolo"
CASE = "FASCICOLO N. 064 · LA TAVOLA SPARITA"
TITLE = "Il dipinto sparito per 70 anni e comprato da un museo di Tokyo: la Tavola Doria"
CH = ["INTRO", "1 · FIRENZE, 1503", "2 · I PROTAGONISTI", "3 · IL MURO CHE COLA", "4 · DAL MURO ALLA TAVOLA", "5 · NAPOLI, 1940", "6 · FUORI DALL'ITALIA", "7 · TOKYO, 1992", "8 · LA CACCIA", "9 · L'ACCORDO E IL RITORNO", "10 · IL MURO DI VASARI", "11 · DOMANDE APERTE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Anghiari': 'Anghiàri', 'Doria': 'Dòria', "d'Angri": "d'Àngri", 'Interkunst': 'Ìnterkunst', 'Hoffmann': 'Òffman', 'Seracini': 'Seracìni', 'Gokita': 'Gokìta', 'Tokyo': 'Tòkio', 'Fuji': 'Fùgi', 'Waldman': 'Uòldman', 'Rubens': 'Rùbens', 'Soderini': 'Soderìni', 'Piccinino': 'Piccinìno', 'Godart': 'Godàr', 'Opificio': 'Opifìcio', 'Uffizi': 'Uffìzi', 'Louvre': 'Lùvr', 'Charles d\'Amboise': 'Sciàrl d\'Ambuàs', 'Magliabechiano': 'Magliabechiàno', 'Morandini': 'Morandìni', 'Scarampo Mezzarota': 'Scaràmpo Mezzaròta', 'Recchia': 'Rècchia', 'UNESCO': 'Unèsco', 'ISTAT': 'Ìstat', 'Locarno': 'Locàrno', 'Louis': 'Luì', 'Art Museum': 'Art Miùsium', 'National Geographic Society': 'Nèscional Gèografic Sosàieti', 'Clio': 'Clìo', 'Bittoni': 'Bittòni', 'Settis': 'Sèttis', 'Pedretti': 'Pedrètti', 'Bottai': 'Bottài', 'Ludovico': 'Ludovìco'}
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
