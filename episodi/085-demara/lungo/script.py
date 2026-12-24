STYLE = "fascicolo"
CASE = "FASCICOLO N. 085 · IL FALSO CHIRURGO"
TITLE = "L'uomo che operò in guerra senza essere medico"
CH = ["INTRO", "1 · IL RAGAZZO DI LAWRENCE", "2 · IL MONASTERO E LA FUGA", "3 · IL DOTTOR FRENCH", "4 · IL CONTO DA PAGARE", "5 · FRATELLO JOHN", "6 · IL TENENTE MEDICO", "7 · A BORDO DEL CAYUGA", "8 · IL MEDICO EROE", "9 · IL MESSAGGIO", "10 · LA RIVISTA E IL CARCERE", "11 · L'ISOLA", "12 · IL LIBRO E IL FILM", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Ferdinand Waldo Demara': 'Fèrdinand Uòldo Demàra', 'Ferdinand Demara': 'Fèrdinand Demàra', 'Fred Demara': 'Fred Demàra', 'Demara': 'Demàra', 'Ferdinand': 'Fèrdinand', 'Waldo': 'Uòldo', 'junior': 'giùnior', 'senior': 'sìnior', 'Lawrence': 'Lòrens', 'Massachusetts': 'Massaciùsets', 'Boston': 'Bòston', 'Rhode Island': 'Ròud Àiland', 'West Newbury': 'Uest Niùberi', 'Anthony Ignolia': 'Èntoni Ignòlia', 'Gethsemani': 'Ghetsèmani', 'Kentucky': 'Kentàki', 'New Melleray': 'Niù Mèlleri', 'Dubuque': 'Dubiùk', 'Iowa': 'Àioua', 'Robert Linton French': 'Ròbert Lìnton Frènch', 'French': 'Frènch', 'New Subiaco': 'Niù Subiàco', 'Arkansas': 'Àrkansò', 'Chicago': 'Scicàgo', 'Milwaukee': 'Miluòki', 'New Jersey': 'Niù Gèrsi', 'Gannon College': 'Gànnon Còllegg', 'Erie': 'Ìri', 'Pennsylvania': 'Pensilvània', 'Los Angeles': 'Los Ènggeles', 'Washington': 'Uòscinton', "Saint Martin's College": 'Seint Màrtins Còllegg', 'Olympia': 'Olìmpia', 'FBI': 'effe bi i', 'Northeastern University': 'Nortìstern Iunivèrsiti', 'Maine': 'Mèin', 'Cecil Hamann': 'Sìsil Hàman', 'Hamann': 'Hàman', 'Alfred': 'Àlfred', 'LaMennais College': 'Lamennè Còllegg', 'Walsh University': 'Uòlsh Iunivèrsiti', 'Ohio': 'Oàio', 'Joseph Cyr': 'Giòsef Sir', 'Joe Cyr': 'Giò Sir', 'Cyr': 'Sir', 'Grand Falls': 'Grand Fols', 'New Brunswick': 'Niù Brànsuik', 'Saint John': 'Seint Gion', 'John': 'Gion', 'Royal Canadian Navy': 'Ròial Canèdian Nèivi', 'Halifax': 'Hàlifax', 'Stadacona': 'Stadacòna', 'Cayuga': 'Caiùga', 'James Plomer': 'Gèims Plòmer', 'Esquimalt': 'Eskuàimolt', 'Victoria': 'Victòria', 'Blaine': 'Blèin', 'TIME': 'Tàim', 'Life': 'Làif', 'Ben Jones': 'Ben Giòns', 'Huntsville': 'Hàntsvil', 'Texas': 'Tèxas', 'North Haven': 'Nort Hèiven', 'Penobscot': 'Penòbscot', 'Martin Godgart': 'Màrtin Gòdgart', 'Bangor Daily News': 'Bèngor Dèili Niùs', 'Harvard': 'Hàrvard', 'Robert Crichton': 'Ròbert Cràiton', 'Crichton': 'Cràiton', 'Random House': 'Rèndom Hàus', 'bestseller': 'bestsèller', 'Hollywood': 'Hòlliud', 'Tony Curtis': 'Tòni Cùrtis', 'Groucho Marx': 'Gràucio Marx', 'Good Samaritan Hospital': 'Gud Samàritan Òspital', 'Anaheim': 'Ànaaim', 'Steve McQueen': 'Stiv Macuìn', 'rascality': 'rascàliti', 'Tim Holmes': 'Tim Hòlms', 'The Conversation': 'De Converséiscion', 'Legion Magazine': 'Lìgion Magasìn', 'Wikipedia': 'Uikipèdia', 'football': 'fùtbol', 'Mare Giallo': 'Mare Giallo'}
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
