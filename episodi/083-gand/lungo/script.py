STYLE = "fascicolo"
CASE = "FASCICOLO N. 083 · I GIUSTI GIUDICI"
TITLE = "Il quadro sparito da 92 anni e l'uomo che disse «solo io so dov'è»"
CH = ["INTRO", "1 · IL CAPOLAVORO", "2 · SEI SECOLI DI GUAI", "3 · BERLINO E VERSAILLES", "4 · LA NOTTE DEL 10 APRILE", "5 · IL BIGLIETTO", "6 · LE LETTERE", "7 · LA STAZIONE E IL TAXI", "8 · L'UOMO DEL COMIZIO", "9 · IL CASSETTO", "10 · È STATO LUI?", "11 · LA GUERRA E LA MINIERA", "12 · LE RICERCHE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Van Eyck': 'Van Èik', 'Hubert': 'Iùbert', 'Jan': 'Ian', 'Goedertier': 'Gùdertir', 'Arsène': 'Arsèn', 'Versailles': 'Versài', 'Louvre': 'Lùvr', 'Joos Vijd': 'Iòs Vèid', 'Vijd': 'Vèid', 'Coppieters': 'Còpiters', 'Meulepas': 'Mèlepas', 'Bruxelles': 'Brussèl', 'Interpol': 'Ìnterpol', 'Neuschwanstein': 'Nòisvanstàin', 'Altaussee': 'Altàusse', 'Kalandeberg': 'Kalàndeberg', 'Goebbels': 'Ghèbbels', 'Monuments Men': 'Mònyuments Men', 'Edward Solly': 'Èduard Sòlli', 'Wetteren': 'Vèteren', 'Dendermonde': 'Dendermònde', 'Georges De Vos': 'Giòrj De Vòs', 'Jef Van der Veken': 'Ièf Van der Vèken', 'Waterloo': 'Vaterlò', 'Pau': 'Pò', 'Henri': 'Anrì'}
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
