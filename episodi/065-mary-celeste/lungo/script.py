STYLE = "fascicolo"
CASE = "FASCICOLO N. 065 · LA NAVE SENZA NESSUNO"
TITLE = "La nave trovata intatta in mezzo all'oceano, con 10 persone sparite: il mistero della Mary Celeste"
CH = ["INTRO", "1 · L'ATLANTICO, 1872", "2 · I PROTAGONISTI", "3 · UNA NAVE SFORTUNATA", "4 · LA PARTENZA", "5 · 4 DICEMBRE 1872", "6 · A BORDO", "7 · GIBILTERRA", "8 · L'UDIENZA", "9 · LE TEORIE", "10 · LO SCRITTORE E I FALSI", "11 · LA FINE DELLA NAVE", "12 · DOMANDE APERTE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Mary Celeste': 'Mèri Selèst', 'Marie Celeste': 'Marì Selèst', 'Dei Gratia': 'Dèi Gràzia', 'Briggs': 'Brigs', 'Morehouse': 'Mòrhaus', 'Deveau': 'Devò', 'Richardson': 'Rìciardson', 'Gilling': 'Ghìlling', 'Head': 'Hed', 'Lorenzen': 'Lòrenzen', 'Volkert': 'Fòlkert', 'Martens': 'Màrtens', 'Goudschaal': 'Gudsciàl', 'Gottlieb': 'Gòtlib', 'Arian': 'Àrian', 'Boz': 'Bos', 'Winchester': 'Uìncester', 'Solly-Flood': 'Sòlli Flad', 'Cochrane': 'Còcren', 'Wareham': 'Uèrham', 'Massachusetts': 'Massaciùsets', 'Spooner': 'Spùner', 'Benjamin': 'Bèngiamin', 'Sarah Elizabeth': 'Sèra Elìsabet', 'Sarah': 'Sèra', 'Cobb': 'Cob', 'Albert': 'Àlbert', 'Andrew': 'Èndru', 'Edward': 'Èduard', 'David Reed': 'Dèivid Rid', 'David': 'Dèivid', 'Oliver': 'Òliver', 'James': 'Gèims', 'Frederick': 'Frèdrik', 'Arthur Conan Doyle': 'Àrtur Cònan Dòil', 'Conan Doyle': 'Cònan Dòil', 'Sea Foam': 'Si Fòum', 'Forest King': 'Fòrest King', 'Arthur': 'Àrtur', "Spencer's Island": 'Spènsers Àiland', 'Fundy': 'Fàndi', 'Joshua Dewis': 'Giòsciua Dùis', 'Amazon': 'Àmazon', 'Robert McLellan': 'Ròbert Mac Lèllan', 'Cape Breton': 'Chèip Brèton', 'Richard Haines': 'Rìciard Hèins', 'Haines': 'Hèins', 'East River': 'Ist Rìver', 'Staten Island': 'Stèten Àiland', 'John Wright': 'Gion Ràit', 'Wright': 'Ràit', 'Sir James': 'Ser Gèims', 'Andrea Sella': 'Andrèa Sèlla', 'Sella': 'Sèlla', 'University College': 'Iuniversiti Còllegg', 'Rose Cottage': 'Ròus Còtegg', 'Cornhill Magazine': 'Còrnhil Màgazin', "J. Habakuk Jephson's Statement": 'Gèi Àbacuc Gèfson Stèitment', 'Habakuk Jephson': 'Àbacuc Gèfson', 'Sherlock Holmes': 'Sciàrlok Hòlms', 'The Strand': 'De Strand', 'Abel Fosdyk': 'Èibel Fòsdaik', 'Fosdyk': 'Fòsdaik', 'A. Howard Linford': 'Èi Hàuard Lìnford', 'John Pemberton': 'Gion Pèmberton', 'Charles Edey Fay': 'Ciàrls Ìdi Fèi', 'Edgar Tuthill': 'Èdgar Tàtil', 'Gilman Parker': 'Ghìlman Pàrker', 'Parker': 'Pàrker', 'Port-au-Prince': 'Por o Prèns', 'Rochelois': 'Rosciluà', 'Clive Cussler': 'Clàiv Càssler', 'Scott St. George': 'Scot Seint Giòrg', 'Boston': 'Bòston', 'New York': 'Niù Iork', 'ISTAT': 'Ìstat', 'Natural': 'Nèciural', 'Azzorre': 'Azzòrre', 'Haiti': 'Haìti', 'Santa Maria': 'Santa Marìa'}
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
