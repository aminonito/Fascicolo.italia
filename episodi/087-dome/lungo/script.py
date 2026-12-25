STYLE = "fascicolo"
CASE = "FASCICOLO N. 087 · IL DIAMANTE FINTO"
TITLE = "La ruspa contro il Millennium Dome per un diamante finto"
CH = ["INTRO", "1 · L'ANNO DEL MILLENNIO", "2 · LA STELLA DEL MILLENNIO", "3 · LA BANDA DEL KENT", "4 · LA SQUADRA VOLANTE", "5 · LE PROVE GENERALI", "6 · LA TRAPPOLA", "7 · IL 7 NOVEMBRE", "8 · LE PRIME ORE", "9 · IL PROCESSO", "10 · LE SENTENZE E L'APPELLO", "11 · DOPO IL DOME", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Millennium Dome': 'Millènnium Dòum', 'Millennium Star': 'Millènnium Stàr', 'Millennium Experience': 'Millènnium Expìrians', 'Millennium Jewel': 'Millènnium Giùel', 'Millennium': 'Millènnium', 'Dome': 'Dòum', 'Money Zone': 'Mani Zòun', 'Greenwich': 'Grìnic', 'Raymond Betson': 'Rèimond Bètson', 'Betson': 'Bètson', 'William Cockram': 'Uìlliam Còcram', 'Cockram': 'Còcram', 'Ciarrocchi': 'Ciarròcchi', 'Robert Adams': 'Ròbert Èdams', 'Adams': 'Èdams', 'Kevin Meredith': 'Kèvin Mèredit', 'Meredith': 'Mèredit', 'Terry Millman': 'Tèrri Mìlman', 'Millman': 'Mìlman', 'Lee Wenham': 'Lì Uènam', 'Wenham': 'Uènam', 'De Beers': 'De Bìrs', 'Flying Squad': 'Flàing Scuòd', 'Sweeney Todd': 'Suìni Tòd', 'Sweeney': 'Suìni', 'Old Bailey': 'Old Bèili', 'Steinmetz': 'Stàinmetz', 'Mbuji-Mayi': 'Mbùgi Màii', 'Zaire': 'Zaìre', 'Nine Elms Lane': 'Nàin Elms Lèin', 'Nine Elms': 'Nàin Elms', 'Aylesford': 'Èilsford', 'Maidstone': 'Mèidston', 'Horsmonden': 'Horsmònden', 'Brenchley': 'Brènchli', 'Collier Street': 'Còllier Strìt', 'Chatham': 'Ciàtam', 'Catford': 'Càtford', 'Bermondsey': 'Bèrmondsi', 'Brighton': 'Bràiton', 'Whitstable': 'Uìtstebol', 'Plumstead': 'Plàmsted', 'Isle of Dogs': 'Àil of Dògs', 'Jon Shatford': 'Gion Sciàtford', 'Shatford': 'Sciàtford', 'Michael Coombe': 'Màicol Cùm', 'Martin Heslop': 'Màrtin Èslop', 'Lord Justice Rose': 'Lord Giàstis Ròus', 'Richard Rogers': 'Rìciard Ròdgers', 'Buro Happold': 'Bùro Hàppold', 'National Audit Office': 'Nàscional Òdit Òfis', 'Natural History Museum': 'Nàciural Hìstori Miusìam', 'Diamonds': 'Dàiamonds', 'Diamond Heist': 'Dàiamond Hàist', 'Diamond': 'Dàiamond', 'Heart of Eternity': 'Hàrt of Itèrniti', 'Sotheby': 'Sòtebi', 'Hong Kong': 'Hong Kong', 'Swanley': 'Suònli', 'Guy Ritchie': 'Gài Rìcci', 'Netflix': 'Nètflix', 'Magician': 'Megìscian', 'JCB': 'gei-si-bì', 'conspiracy to rob': 'conspìrasi tu ròb', 'conspiracy': 'conspìrasi', 'Scotland Yard': 'Scòtland Iàrd', 'Experience': 'Expìrians', 'skipper': 'skìpper', 'intelligence': 'intèlligens', 'Kent': 'Kènt', 'Regno Unito': 'Regno Unito', 'Lotteria': 'Lotteria', 'Londra': 'Londra', 'Carabinieri': 'Carabinieri', 'caveau': 'cavò', 'Repubblica Democratica del Congo': 'Repubblica Democràtica del Congo', 'carati': 'caràti'}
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
