STYLE = "fascicolo"
CASE = "FASCICOLO N. 079 · IL CAVEAU DI PASQUA"
TITLE = "Il capo aveva 76 anni e la tessera del bus: 73 cassette svuotate a Pasqua"
CH = ["INTRO", "1 · IL QUARTIERE DEI DIAMANTI", "2 · I PROTAGONISTI", "3 · IL PIANO", "4 · GIOVEDÌ 2 APRILE", "5 · IL RITORNO", "6 · LA SCOPERTA", "7 · L'INDAGINE", "8 · GLI ARRESTI", "9 · IL PROCESSO", "10 · BASIL", "11 · COSA È SUCCESSO DOPO", "12 · DOMANDE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Hatton Garden Safe Deposit': 'Hàtton Gàrden Sèif Depòsit', 'The Hatton Garden Job': 'De Hàtton Gàrden Giob', 'Hatton Garden': 'Hàtton Gàrden', 'Sir Christopher Hatton': 'Sir Crìstofer Hàtton', 'Christopher Kinch': 'Crìstofer Kinc', 'Kinch': 'Kinc', 'Hatton': 'Hàtton', 'Elisabetta Prima': 'Elisabètta Prima', 'Ely': 'Ìli', 'City': 'Sìti', 'West End': 'Uest End', 'Sudafrica': 'Sudàfrica', 'De Beers': 'De Bìrs', 'Graff': 'Graf', 'Brian Reader': 'Bràian Rìder', 'Reader': 'Rìder', 'Kent': 'Kent', "Brink's-Mat": 'Brinks Mat', 'John Collins': 'Gion Còllins', 'Kenny': 'Kènni', 'Collins': 'Còllins', 'Islington': 'Ìslington', 'Terry Perkins': 'Tèrri Pèrkins', 'Perkins': 'Pèrkins', 'Security Express': 'Secùriti Exprèss', 'Daniel Jones': 'Dàniel Giòuns', 'Jones': 'Giòuns', 'Carl Wood': 'Carl Uud', 'Wood': 'Uud', 'William Lincoln': 'Uìlliam Lìncoln', 'Lincoln': 'Lìncoln', 'Billy': 'Bìlli', 'Hugh Doyle': 'Hiù Dòil', 'Doyle': 'Dòil', 'Enfield': 'Ènfild', 'Basil': 'Bèsil', 'Castle': 'Càssol', 'Pentonville Road': 'Pèntonvil Ròud', 'Kingsway': 'Kìngsuei', 'Greville Street': 'Grèvil Strìt', 'London Bridge': 'Làndon Brig', 'Twickenham': 'Tuìkenam', 'Mercedes': 'Mercèdes', 'Ginger': 'Gìnger', 'Daily Mirror': 'Dèili Mìrror', 'Scotland Yard': 'Scòtland Iàrd', 'Flying Squad': 'Flàing Scuòd', 'Leather Lane': 'Lèder Lein', 'AP': 'a pi', 'Dartford': 'Dàrtford', 'Belmarsh': 'Bèlmarsh', 'Edmonton': 'Èdmonton', 'Woolwich Crown Court': 'Uùlic Cràun Cort', 'Woolwich': 'Uùlic', 'Philip Evans': 'Fìlip Èvans', 'HuffPost': 'Hàf Post', 'Michael Seed': 'Màicol Sìid', 'Seed': 'Sìid', 'Cambridge': 'Chèimbrig', 'Nottingham': 'Nòttingam', 'King of Thieves': 'King of Tìvs', 'Michael Caine': 'Màicol Chein', 'Wikipedia': 'Uikipèdia', 'Pasquetta': 'Pasquètta'}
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
