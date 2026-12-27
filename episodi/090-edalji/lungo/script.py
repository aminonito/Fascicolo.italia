STYLE = "fascicolo"
CASE = "FASCICOLO N. 090 · L'AVVOCATO MIOPE"
TITLE = "L'avvocato miope condannato a 7 anni per un crimine notturno"
CH = ['INTRO', '1 · GREAT WYRLEY', '2 · IL VICARIO DI BOMBAY', '3 · LE PRIME LETTERE', '4 · LA PERSECUZIONE', '5 · I PROTAGONISTI', '6 · 1903', '7 · LA NOTTE DEL PONY', '8 · LE PROVE', '9 · IL PROCESSO', '10 · TRE ANNI IN CELLA', '11 · CONAN DOYLE', '12 · LA COMMISSIONE', '13 · DOPO', '14 · LE DOMANDE APERTE', '15 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'George Edalji': 'Giòrg Edàlgi', 'Shapurji Edalji': 'Sciapùrgi Edàlgi', 'Shapurji': 'Sciapùrgi', 'Edalji': 'Edàlgi', 'George Anson': 'Giòrg Ànson', 'Anson': 'Ànson', 'George': 'Giòrg', 'Great Wyrley': 'Greit Uàirli', 'Wyrley': 'Uàirli', 'Arthur Conan Doyle': 'Àrtur Cònan Dòil', 'Sir Arthur Wilson': 'Ser Àrtur Uìlson', 'Conan Doyle': 'Cònan Dòil', 'Doyle': 'Dòil', 'Sherlock Holmes': 'Shèrlok Hòlms', 'Holmes': 'Hòlms', 'Charlotte Stoneham': 'Sciàrlot Stònam', 'Charlotte': 'Sciàrlot', 'Horace': 'Hòras', 'Maud': 'Mod', 'Birmingham': 'Bèrmingam', 'Staffordshire': 'Stàfforshir', 'Shropshire': 'Shròpshir', 'Stafford': 'Stàfford', 'Walsall': 'Uòlsol', 'Daily Telegraph': 'Dèili Tèlegraf', 'Telegraph': 'Tèlegraf', 'Herbert Gladstone': 'Hèrbert Glàdston', 'Gladstone': 'Glàdston', 'Welwyn Garden City': 'Uèluin Gàrden Siti', 'Julian Barnes': 'Giùlian Barns', 'Thomas Gurrin': 'Tòmas Gàrrin', 'Gurrin': 'Gàrrin', 'Spectator': 'Spectèitor', 'The Lancet': 'De Lànset', 'Lancet': 'Lànset', 'Truth': 'Trut', 'Mason College': 'Mèison Còlleg', 'Wikipedia': 'Uikipèdia', 'Lichfield': 'Lìcfild', 'Shrabani Basu': 'Shràbani Bàsu', 'Kipling': 'Kìpling', 'Adolf Beck': 'Àdolf Bec', 'Beck': 'Bec', 'British Heritage': 'Brìtisc Hèritag', 'Open University': 'Òpen Iunivèrsiti', 'Murder Mayhem': 'Mèrder Mèiem', 'Mental Floss': 'Mèntal Flos', 'The Better India': 'De Bètter Ìndia', 'Victorian Web': 'Victòrian Ueb', 'Quarter Sessions': 'Quòrter Sèscions', 'Roger Yelverton': 'Ròger Ièlverton', 'Campbell': 'Kèmbel', 'Criminal Appeal Act': 'Crìminal Appìl Act', 'Railway Law for the Man in the Train': 'Rèiluei Lo for de Men in de Trein', 'solicitor': 'solìsitor', 'chief constable': 'cif cònstabol', 'free pardon': 'fri pàrdon', 'penal servitude': 'pìnal sèrvitiud', 'Arthur': 'Àrtur', 'Canterbury': 'Cànterberi', 'Oxford': 'Òxford', 'Bombay': 'Bombèi', 'Charing Cross': 'Ciàring Cros', 'Wilson': 'Uìlson', 'Bahamas': 'Baàmas', 'Zoroastro': 'Zoroàstro', 'gujarati': 'gugiaràti', 'Brookes': 'Bruks'}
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
