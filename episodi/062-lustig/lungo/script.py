STYLE = "fascicolo"
CASE = "FASCICOLO N. 062 · LA TORRE EIFFEL VENDUTA"
TITLE = "L'uomo che vendette la Torre Eiffel come ferro vecchio: la truffa del conte Lustig"
CH = ["INTRO", "1 · PARIGI, 1925", "2 · I PROTAGONISTI", "3 · LA SCUOLA DEL CONTE", "4 · L'IDEA", "5 · IL GIORNO DELLA VENDITA", "6 · LA FUGA E IL SILENZIO", "7 · IL SECONDO TENTATIVO", "8 · LA SCATOLA PER FARE SOLDI", "9 · I DOLLARI FALSI", "10 · L'ARRESTO E L'EVASIONE", "11 · IL PROCESSO E ALCATRAZ", "12 · DOMANDE APERTE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Victor Lustig': 'Victor Lùstig', 'Lustig': 'Lùstig', 'Gustave Eiffel': 'Gustàv Èiffel', 'Eiffel': 'Èiffel', 'André Poisson': 'Andrè Puassòn', 'Poisson': 'Puassòn', 'Hôtel de Crillon': 'Otèl de Criiòn', 'Crillon': 'Criiòn', 'place de la Concorde': 'plas de la Concòrd', 'Hostinné': 'Hòstinne', 'Guy de Maupassant': 'Ghi de Mopassàn', 'Maupassant': 'Mopassàn', 'Dumas': 'Dümà', 'Capone': 'Capòne', 'William Watts': 'Uìliam Uòts', 'Watts': 'Uòts', 'Tom Shaw': 'Tom Sciò', 'Billy May': 'Billi Mèi', 'Mae Scheible': 'Mèi Sciàibol', 'Secret Service': 'Sìcret Sèrvis', 'Pittsburgh': 'Pìtsburg', 'Springfield': 'Springfìld', 'Alcatraz': 'Àlcatraz', 'Times Square': 'Taims Scuèr', 'Manhattan': 'Manàttan', 'Broadway': 'Brodué', 'Robert Duval': 'Ròbert Duvàl', 'Robert Miller': 'Ròbert Miller', 'Nebraska': 'Nebràska', 'Missouri': 'Missùri', 'Texas': 'Tèxas', 'New Jersey': 'Niu Gèrsi', 'Pennsylvania': 'Pensilvània', 'Victor Hugo': 'Victor Ügò', 'San Francisco': 'San Francìsco', 'Chicago': 'Cicàgo', 'Boemia': 'Boèmia', 'Dresda': 'Drèsda', 'Maurice Koechlin': 'Morìs Kèclin', 'Koechlin': 'Kèclin', 'Émile Nouguier': 'Emìl Nughiè', 'Nouguier': 'Nughiè', 'William McSherry': 'Uìliam Mac Scèrri'}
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
