STYLE = "fascicolo"
CASE = "FASCICOLO N. 070 · L'ORO DI TROIA"
TITLE = "Il tesoro «di Priamo» più antico di 1.000 anni e nascosto 50 anni a Mosca"
CH = ["INTRO", "1 · IL MITO DI TROIA", "2 · I PROTAGONISTI", "3 · IL MERCANTE", "4 · LA COLLINA", "5 · IL GIORNO DEL TESORO", "6 · LA FUGA IN GRECIA", "7 · LA CAUSA DI ATENE", "8 · BERLINO", "9 · LA GUERRA", "10 · IL SEGRETO DI MOSCA", "11 · LE DOMANDE APERTE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Heinrich Schliemann': 'Àinrich Shlìman', 'Schliemann': 'Shlìman', 'Hisarlik': 'Hissarlìk', 'Frank Calvert': 'Frènk Càlvert', 'Calvert': 'Càlvert', 'Neubukow': 'Nòibukof', 'Meclemburgo': 'Meclembùrgo', 'Pinarbaşı': 'Pìnarbashi', 'Troade': 'Tròade', 'Wilhelm Unverzagt': 'Vìlhelm Ùnferzagt', 'Unverzagt': 'Ùnferzagt', 'Wilhelm Dörpfeld': 'Vìlhelm Dèrpfeld', 'Dörpfeld': 'Dèrpfeld', 'Rudolf Virchow': 'Rùdolf Fìrcof', 'Puškin': 'Pùshkin', 'Irina Antonova': 'Irìna Antònova', 'Konstantin Akinsha': 'Konstantìn Akìnsha', 'Grigorij Kozlov': 'Grigòrij Kozlòf', 'Ernst Ziller': 'Èrnst Tsìller', 'Halle': 'Hàlle', 'Rostock': 'Ròstock', 'Sorbona': 'Sorbòna', 'Sacramento': 'Sacramènto', 'Ermitage': 'Ermitàge', 'Smithsonian': 'Smitsònian', 'The Art Newspaper': 'Di Art Niùspeiper', 'Moscow Times': 'Màscou Tàims', 'ARTnews': 'Art niùs', 'Archaeology': 'Arkiòlogi', 'World History Encyclopedia': 'Uòrld Hìstori Ensaiclopìdia', 'Wikipedia': 'Uikipìdia', 'Istanbul': 'Ìstanbul', 'Itaca': 'Ìtaca', 'Achei': 'Achèi', 'Ettore': 'Èttore', 'Paride': 'Pàride', 'Micene': 'Micène', 'Agamennone': 'Agamennóne', 'Natale': 'Natàle', 'Napoli': 'Nàpoli', 'Pompei': 'Pompèi'}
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
