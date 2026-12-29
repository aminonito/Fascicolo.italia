STYLE = "fascicolo"
CASE = "FASCICOLO N. 095 · IL LEONARDO RUBATO A DRUMLANRIG"
TITLE = "I 2 finti turisti che rubarono un Leonardo: la Madonna dei fusi sparita per 4 anni"
CH = ['INTRO', '1 · LEONARDO', '2 · LA LETTERA', '3 · DUE VERSIONI', '4 · IL CASTELLO', '5 · IL 27 AGOSTO', '6 · LA CACCIA', '7 · LA TRATTATIVA', '8 · GLASGOW', '9 · IL PROCESSO', '10 · LA CAUSA', '11 · IL RITORNO', '12 · LE DOMANDE', '13 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Drumlanrig': 'Dramlànrig', 'Buccleuch': 'Baclù', 'Lansdowne': 'Lènsdaun', 'Glasgow': 'Glàsgou', 'Dumfries and Galloway': 'Damfrìs end Gàllouei', 'Dumfries': 'Damfrìs', 'Florimond Robertet': 'Florimòn Robertè', 'Robertet': 'Robertè', 'Blois': 'Bluà', 'Volkswagen Golf': 'Folksvàgen Gòlf', 'Golf': 'Gòlf', 'Marshall Ronald': 'Màrsciall Rònald', 'Ronald': 'Rònald', 'Calum Jones': 'Càlum Giòuns', 'David Boyce': 'Dèivid Bòis', 'Robert Graham': 'Ròbert Grèiam', 'John Doyle': 'Gion Dòil', 'John Craig': 'Gion Crèig', 'John Scott': 'Gion Scòt', 'Richard Scott': 'Rìciard Scòt', 'Lord Brailsford': 'Lord Brèilsford', 'Crimewatch': 'Cràimuotch', 'BBC': 'bi bi ci', 'The Missing Madonna': 'De Mìssing Madònna', 'Kenneth Griffin': 'Kènnet Grìffin', 'Metropolitan Museum': 'Metropòlitan Miusìum', 'Metropolitan': 'Metropòlitan', 'Art Institute': 'Art Ìnstitiut', 'National Gallery of Scotland': 'Nèscional Gàlleri of Scòtland', 'The Art Newspaper': 'De Art Niùspeiper', 'Daily Beast': 'Dèili Bìst', 'South China Morning Post': 'Sàut Ciàina Mòrning Pòst', 'Irish Times': 'Àirish Tàims', 'RTÉ': 'erre ti è', 'TIME': 'Tàim', 'Martin Kemp': 'Màrtin Kèmp', 'Wikipedia': 'Uikipèdia', 'Artribune': 'Artribiùn', 'FBI': 'effe bi ai', 'not proven': 'not prùuven', 'Louvre': 'Lùvr', 'Chicago': 'Scicàgo', 'New York': 'Niu Iòrk', 'sting': 'sting', 'Verrocchio': 'Verròcchio'}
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
