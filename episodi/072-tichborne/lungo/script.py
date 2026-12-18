STYLE = "fascicolo"
CASE = "FASCICOLO N. 072 · IL PRETENDENTE"
TITLE = "Il macellaio che si finse un nobile e la madre disse «è lui»"
CH = ["INTRO", "1 · L'EPOCA", "2 · I PROTAGONISTI", "3 · IL NAUFRAGIO", "4 · GLI ANNUNCI", "5 · IL VIAGGIO", "6 · PARIGI", "7 · I DUBBI", "8 · IL PROCESSO CIVILE", "9 · IL PROCESSO PENALE", "10 · DOPO IL VERDETTO", "11 · LE DOMANDE APERTE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Arthur Cubitt': 'Àrtur Kiùbit', 'Michael Guilfoyle': 'Màikol Ghìlfoil', 'Pauline': 'Polìn', 'Rakaia': 'Rakàia', 'Middleton': 'Mìdolton', 'Hobart': 'Hòbart', 'Sydney': 'Sìdni', 'Melbourne': 'Mèlburn', 'Foster': 'Fòster', 'William': 'Uìlliam', 'Gibbes': 'Gibbs', 'Henriette': 'Anriètt', 'James': 'Gèims', 'Edward': 'Èduard', 'Alfred': 'Àlfred', 'Katherine': 'Kàterin', 'Anthony': 'Àntoni', 'Francis': 'Frènsis', 'George': 'Giòrg', 'Whalley': 'Uòli', 'Charles': 'Ciàrls', 'Castro': 'Càstro', 'Thomas': 'Tòmas', 'John': 'Gion', 'Vincent': 'Vìnsent', 'Lord': 'Lord', 'Times': 'Tàims', 'The People': 'De Pìpol', 'Hôtel de Lille': 'Otèl de Lil', 'New York': 'Niu Iòrk', 'Gazzetta': 'Gazzetta', 'Stonyhurst': 'Stòniherst', 'Bella': 'Bèlla', 'Osprey': 'Òsprei', 'Lushington': 'Làshington', 'Bovill': 'Bòvil', 'Bellew': 'Bèliu', 'Baigent': 'Bèigent', 'Newgate': 'Niùghet', 'Kenealy': 'Kenìli', 'Cockburn': 'Kòbern', 'Hawkins': 'Hòkins', 'Paddington': 'Pèddington', 'Woodruff': 'Uùdraf', 'Wapping': 'Uòpping', 'Orton': 'Òrton', 'Arthur': 'Àrtur', 'Roger': 'Ròger', 'Tichborne': 'Tìciborn', 'Doughty': 'Dàuti', 'Hannah Frances': 'Hànna Frènsis', 'Biddulph': 'Bìddalf', 'Gosford': 'Gòsford', 'Gippsland': 'Ghìpsland', 'Bogle': 'Bògol', 'Holmes': 'Hòlms', 'Onslow': 'Ònslo', 'Valparaíso': 'Valparaìso', 'Melipilla': 'Melipìglia', 'Wagga Wagga': 'Uògga Uògga', 'Hampshire': 'Èmpsciar', 'Alresford': 'Òlsford', 'Stoke': 'Stòuk', 'Evening Standard': 'Ìvning Stèndard', 'Gesù': 'Gesù'}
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
