STYLE = "fascicolo"
CASE = "FASCICOLO N. 092 · LA RAPINA ALLA RADIO"
TITLE = "Il radioamatore che ascoltò in diretta una rapina in banca: la polizia ne controllò 750"
CH = ['INTRO', '1 · LONDRA, 1971', '2 · I PROTAGONISTI', '3 · IL PIANO', '4 · IL TUNNEL', '5 · IL WEEKEND', '6 · LA VOCE NELLA RADIO', '7 · LA CACCIA', '8 · LUNEDÌ MATTINA', '9 · LA SVOLTA', '10 · IL PROCESSO', '11 · DOPO', '12 · LE DOMANDE APERTE', '13 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Lloyds Bank': 'Lòids Benk', 'Lloyds': 'Lòids', 'Baker Street': 'Bèiker Strit', 'Marylebone Road': 'Mèrilebon Ròud', 'Marylebone Lane': 'Mèrilebon Lèin', 'Marylebone': 'Mèrilebon', 'Sherlock Holmes': 'Shèrlock Hòlms', 'Holmes': 'Hòlms', 'Arthur Conan Doyle': 'Àrtur Cònan Dòil', 'Robert Rowlands': 'Ròbert Ròulands', 'Rowlands': 'Ròulands', 'Wimpole Street': 'Uìmpol Strit', 'Wimpole': 'Uìmpol', 'Anthony Gavin': 'Àntoni Gàvin', 'Gavin': 'Gàvin', 'Reginald Tucker': 'Règinald Tàcker', 'Reg Tucker': 'Reg Tàcker', 'Tucker': 'Tàcker', 'Reg': 'Reg', 'Thomas Stephens': 'Tòmas Stìvens', 'Stephens': 'Stìvens', 'Benjamin Wolfe': 'Bèngiamin Uùlf', 'Desmond Wolfe': 'Dèsmond Uùlf', 'Wolfe': 'Uùlf', 'Le Sac': 'Le Sàc', 'Chicken Inn': 'Cìchen Inn', 'Scotland Yard': 'Scòtland Iàrd', 'Flying Squad': 'Flàiing Skuòd', 'Radio Luxembourg': 'Ràdio Lussemburgo', 'Old Bailey': 'Old Bèili', 'Mickey Gervaise': 'Mìchi Gervèis', 'Skinny': 'Schìnni', 'Bobby Mills': 'Bòbi Mils', 'Gangji': 'Gàngi', 'D-Notice': 'Di Nòtis', 'The Bank Job': 'De Benk Giòb', 'Jason Statham': 'Gèison Stèitam', 'Wikipedia': 'Uikipèdia', 'Sky HISTORY': 'Scai Hìstori', 'History.com': 'Hìstori punto com', 'Crime Magazine': 'Craim Magasìn', 'Flashbak': 'Flèsbac', 'SleuthSayers': 'Slùtseiers', 'Sunday Express': 'Sàndei Exprès', 'Daily Mail': 'Dèili Mèil', 'Spyscape': 'Spàiskeip', 'Camden New Journal': 'Càmden Niù Giòrnal', 'Mark Newberry': 'Mark Niùberri', 'Newberry': 'Niùberri', 'Shady Old Lady': 'Shèidi Old Lèidi', 'Royal Fusiliers': 'Ròial Fiusilìers', 'Guardian': 'Gàrdian', 'A&E': 'Èi end Ì', 'walkie-talkie': 'uòki tòki', 'stone': 'stòun', 'Australia': 'Australia'}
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
