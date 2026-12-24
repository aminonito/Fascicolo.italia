STYLE = "fascicolo"
CASE = "FASCICOLO N. 084 · 11 GIORNI"
TITLE = "La scrittrice sparita per 11 giorni e ritrovata con un altro nome"
CH = ["INTRO", "1 · LA RAGAZZA DI TORQUAY", "2 · LA VIGILIA DEL 1914", "3 · L'ANNO NERO", "4 · LA SERA DEL 3 DICEMBRE", "5 · L'AUTO NELLA CAVA", "6 · LA CACCIA", "7 · SCRITTORI E MEDIUM", "8 · L'ALBERGO TERMALE", "9 · IL RICONOSCIMENTO", "10 · LA SPIEGAZIONE", "11 · LE IPOTESI", "12 · DOPO HARROGATE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Agatha Mary Clarissa Miller': 'Àgata Mèri Clarìssa Mìller', 'Agatha Christie': 'Àgata Cristi', 'Agatha Miller': 'Àgata Mìller', 'Agatha': 'Àgata', 'Christie': 'Cristi', 'Archibald': 'Àrcibald', 'Archie': 'Àrci', 'Nancy Neele': 'Nènsi Nìil', 'Teresa Neele': 'Teresa Nìil', 'Theresa': 'Terìsa', 'Neele': 'Nìil', 'Torquay': 'Torchì', 'Harrogate Hydro': 'Hàrrogheit Àidro', 'Harrogate': 'Hàrrogheit', 'Sunningdale': 'Sànningdeil', 'Newlands Corner': 'Niùlands Còrner', 'Newlands': 'Niùlands', 'Guildford': 'Ghìlford', 'Surrey': 'Sàrri', 'Morris Cowley': 'Mòrris Càuli', 'Silent Pool': 'Sàilent Pùl', 'Arthur Conan Doyle': 'Àrtur Cònan Dòil', 'Conan Doyle': 'Cònan Dòil', 'Sherlock Holmes': 'Shèrlok Hòlms', 'Dorothy Sayers': 'Dòroti Sèiers', 'Sayers': 'Sèiers', 'Daily News': 'Dèili Niùs', 'Daily Mail': 'Dèili Mèil', 'Swan Hydropathic Hotel': 'Suòn Idropàtic Otèl', 'Old Swan Hotel': 'Old Suòn Otèl', 'Max Mallowan': 'Max Màlouan', 'Yorkshire': 'Iòrkscer', 'North Yorkshire': 'Nort Iòrkscer', 'Devon': 'Dèvon', 'Dartmoor': 'Dàrtmur', 'Bodley Head': 'Bòdli Hed', 'Hercule Poirot': 'Ercùl Puarò', 'Poirot': 'Puarò', 'Styles': 'Stàils', 'Roger Ackroyd': 'Ròger Àcroid', 'Mary Westmacott': 'Mèri Uèstmacot', 'Andrew Norman': 'Èndriu Nòrman', 'Jared Cade': 'Gèred Kèid', 'Cade': 'Kèid', 'Laura Thompson': 'Lòra Tòmson', 'Thompson': 'Tòmson', 'Lucy Worsley': 'Lùsi Uòrsli', 'Worsley': 'Uòrsli', 'Vanessa Redgrave': 'Vanessa Rèdgreiv', 'Michael Apted': 'Màikol Àpted', 'Frederick': 'Frèderik', 'Madge': 'Megg', 'Royal Flying Corps': 'Ròial Flàing Cor', 'Berkshire': 'Bàrkscer', 'Winterbrook': 'Uìnterbruk', 'Wallingford': 'Uòllingford', 'Cholsey': 'Ciòlsi', 'Nottingham': 'Nòttingam', 'Normattiva': 'Normattìva', 'Croce Rossa': 'Croce Rossa', 'Ur,': 'Ur,', "King's Cross": 'Kings Cross', 'Clarissa': 'Clarìssa', 'banjo': 'bènjo', 'reception': 'reséption', 'medium': 'mìdium', 'Ackroyd': 'Àcroid'}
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
