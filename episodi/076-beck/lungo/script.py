STYLE = "fascicolo"
CASE = "FASCICOLO N. 076 · L'UOMO SBAGLIATO DI LONDRA"
TITLE = "L'uomo condannato 2 volte per i reati di un altro"
CH = ["INTRO", "1 · LONDRA, 1895", "2 · I PROTAGONISTI", "3 · IL TRUFFATORE DEL 1877", "4 · VICTORIA STREET", "5 · LE DIECI DONNE", "6 · IL PROCESSO", "7 · PORTLAND", "8 · DI NUOVO", "9 · IL VERO COLPEVOLE", "10 · LA COMMISSIONE", "11 · LA CORTE D'APPELLO", "12 · DOMANDE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Adolf Beck': 'Àdolf Bek', 'Beck': 'Bek', 'Ottilie Meissonier': 'Otìlie Mesoniè', 'Meissonier': 'Mesoniè', 'Victoria Street': 'Victòria Strìt', 'Forrest Fulton': 'Fòrrest Fùlton', 'Fulton': 'Fùlton', 'Thomas Gurrin': 'Tòmas Gàrrin', 'Gurrin': 'Gàrrin', 'Horace Avory': 'Òras Èivori', 'William Grantham': 'Uìlliam Grèntam', 'Grantham': 'Grèntam', 'John Kane': 'Gion Kein', 'Kane': 'Kein', 'Paulina Scott': 'Paolìna Scot', 'William Thomas': 'Uìlliam Tòmas', 'Wilhelm Meyer': 'Vìlhelm Màier', 'Mayer': 'Màier', 'Meyer': 'Màier', 'Weiss': 'Vàis', 'John Smith': 'Gion Smit', 'Smith': 'Smit', 'Lord Wilton de Willoughby': 'Lord Uìlton de Uìlobi', 'Lord Winton de Willoughby': 'Lord Uìnton de Uìlobi', 'Willoughby': 'Uìlobi', 'George Sims': 'Giòrg Sims', 'Daily Mail': 'Dèili Mèil', 'Arthur Conan Doyle': 'Àrtur Cònan Dòil', 'Sherlock Holmes': 'Shèrlock Hòlms', 'Sir Richard Henn Collins': 'Ser Rìciard Hen Còllins', 'Master of the Rolls': 'Màster of de Ròls', 'Home Office': 'Hom Òffis', 'Old Bailey': 'Old Bèili', 'Portland': 'Pòrtland', 'Dorset': 'Dòrset', 'Middlesex Hospital': 'Mìddlesex Òspital', 'Scotland Yard': 'Scòtland Iàrd', 'Common Serjeant': 'Còmmon Sàrgent', 'penal servitude': 'pìnal sèrvitiud', 'free pardon': 'fri pàrdon', 'Spectator': 'Spectèitor', 'Times': 'Tàims', 'Criminal Appeal Act': 'Crìminal Appìl Act', 'Court of Criminal Appeal': 'Cort of Crìminal Appìl', 'Arthur Balfour': 'Àrtur Bàlfur', 'Balfour': 'Bàlfur', 'Open University': 'Òpen Iunivèrsiti', 'Buenos Aires': 'Buènos Àires', 'Westminster': 'Uèstminster', 'yacht': 'iòt', 'Galles': 'Galles', 'Vienna': 'Viènna', 'Barillà': 'Barillà'}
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
