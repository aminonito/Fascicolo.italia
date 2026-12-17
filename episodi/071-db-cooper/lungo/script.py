STYLE = "fascicolo"
CASE = "FASCICOLO N. 071 · VOLO 305"
TITLE = "L'uomo che si lanciò da un aereo con 200.000 dollari e sparì"
CH = ["INTRO", "1 · L'EPOCA", "2 · I PROTAGONISTI", "3 · L'IMBARCO", "4 · IL BIGLIETTO", "5 · SEATTLE", "6 · IL SALTO", "7 · LA CACCIA", "8 · IL FASCICOLO SENZA COLPEVOLE", "9 · I SOLDI NEL FIUME", "10 · COSA È CAMBIATO", "11 · LE DOMANDE APERTE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Seattle First National Bank': 'Siàtol Fèrst Nèscional Bènk', 'Northwest Orient Airlines': 'Nòrtuest Òrient Èrlains', 'Northwest Orient': 'Nòrtuest Òrient', 'Florence Schaffner': 'Flòrens Shàfner', 'Schaffner': 'Shàfner', 'Tina Mucklow': 'Tìna Màcklou', 'Mucklow': 'Màcklou', 'Portland': 'Pòrtland', 'Seattle': 'Siàtol', 'Tacoma': 'Tacòma', 'Reno': 'Rìno', 'Cooper vane': 'Kùper vèin', 'Dan Cooper': 'Dèn Kùper', 'Cooper': 'Kùper', 'Boeing': 'Bòing', 'Brian Ingram': 'Bràian Ìngram', 'Ingram': 'Ìngram', 'Tena Bar': 'Tìna Bar', 'Columbia': 'Colùmbia', 'Vancouver': 'Vencùver', 'Washington': 'Uòshington', 'Oregon': 'Òregon', 'Nevada': 'Nevàda', 'Richard McCoy': 'Rìciard Makkòi', 'McCoy': 'Makkòi', 'Kenneth Christiansen': 'Kènnet Krìstiansen', 'Robert Rackstraw': 'Ròbert Ràkstro', 'JCPenney': 'Gei Si Pènni', 'NORJAK': 'Nòrgiak', 'John Doe': 'Gion Dòu', 'Città del Messico': 'Città del Mèssico', 'bourbon': 'bùrbon', 'hostess': 'òstess', 'gate': 'ghèit', 'metal detector': 'mètal ditèctor', 'microfilm': 'microfìlm', 'Belgio': 'Bèlgio', 'Messico': 'Mèssico'}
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
