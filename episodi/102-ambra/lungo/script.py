STYLE = "fascicolo"
CASE = "FASCICOLO N. 102 · LA STANZA D'AMBRA SPARITA"
TITLE = "La stanza di 6 tonnellate d'ambra sparita nel 1945: il mistero della Camera d'ambra"
CH = ['INTRO', "1 · L'ORO DEL BALTICO", '2 · I PROTAGONISTI', '3 · IL DONO', '4 · LA MERAVIGLIA', '5 · SMONTATA IN 36 ORE', '6 · KÖNIGSBERG', '7 · LA SCOMPARSA', '8 · LE RICERCHE', '9 · LA SVOLTA', '10 · LA RICOSTRUZIONE', '11 · LE VERSIONI', '12 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Königsberg': 'Kònigsberg', 'Andreas Schlüter': 'Andrèas Sciliùter', 'Schlüter': 'Sciliùter', 'Gottfried Wolfram': 'Gòtfrid Vòlfram', 'Gottfried Turau': 'Gòtfrid Tùrau', 'Wolfram': 'Vòlfram', 'Ernst Schacht': 'Ernst Sciacht', 'Carskoe Selo': 'Zàrskoie Selò', 'Carskoe': 'Zàrskoie', 'Charlottenburg': 'Sciarlòttenburg', 'Brandeburgo': 'Brandebùrgo', 'Alfred Rohde': 'Àlfred Ròde', 'Rohde': 'Ròde', 'Anatolij Kuchumov': 'Anatòli Kuciùmov', 'Kuchumov': 'Kuciùmov', 'Aleksandr Brusov': 'Aleksàndr Brùsov', 'Brusov': 'Brùsov', 'Aleksandr Kedrinskij': 'Aleksàndr Kedrìnski', 'Kedrinskij': 'Kedrìnski', 'Vladimir Putin': 'Vladìmir Pùtin', 'Gerhard Schröder': 'Gèrhard Scròder', 'Ruhrgas': 'Rùrgas', 'Karlsruhe': 'Kàrlsrue', 'Burkhardt Göres': 'Bùrkhart Gòres', 'Smithsonian': 'Smitsònian', 'History Hit': 'Hìstori Hit', 'History': 'Hìstori', 'Moscow Times': 'Mòscou Tàims', 'Radio Free Europe': 'Ràdio Fri Iùrop', 'TASS': 'Tass', 'Kaliningrad': 'Kaliningràd', 'Sambia': 'Sàmbia', 'Barbarossa': 'Barbaròssa', 'Rastrelli': 'Rastrèlli', 'Bartolomeo Francesco': 'Bartolomèo Francésco', 'Stalin': 'Stàlin', 'Wikipedia': 'Uikipèdia', 'Danzica': 'Dànzica', 'Leningrado': 'Leningràdo', 'Sassonia': 'Sassònia', 'Brema': 'Brèma', 'Svezia': 'Svèzia'}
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
def PRE(t):
    from num2words import num2words
    def tm(m):
        h, mi = int(m.group(1)), int(m.group(2))
        sp = num2words(h, lang='it') + ("" if mi == 0 else " e " + num2words(mi, lang='it'))
        return f"[{m.group(0)}|{sp}]"
    t = re.sub(r"(?<![\[\d])\b(\d{1,2}):(\d{2})\b", tm, t)
    t = re.sub(r"(?<![\[\d])\b(\d{1,3}(?:\.\d{3})+)\b", lambda m: f"[{m.group(1)}|{num2words(int(m.group(1).replace('.', '')), lang='it')}]", t)
    return t
SCENES_H = [S(ch, PRE(t)) for ch, t, _ in SC]
SCENES = [p for _, p in SCENES_H]
HEADERS = [CH[h] for h, _ in SCENES_H]

def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
