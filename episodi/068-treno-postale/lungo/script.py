STYLE = "fascicolo"
CASE = "FASCICOLO N. 068 · IL TRENO SVUOTATO IN 15 MINUTI"
TITLE = "Il treno svuotato in 15 minuti: la banda tradita da una partita a Monopoli (1963)"
CH = ["INTRO", "1 · IL TRENO POSTALE", "2 · I PROTAGONISTI", "3 · IL PIANO", "4 · LA NOTTE DELL'8 AGOSTO", "5 · LA FATTORIA", "6 · L'INDAGINE", "7 · LA SVOLTA", "8 · IL PROCESSO", "9 · LE EVASIONI", "10 · COSA SUCCEDE DOPO", "11 · LE DOMANDE APERTE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Glasgow': 'Glàsgou', 'Euston': 'Iùston', 'Cheddington': 'Cèddington', 'Leighton Buzzard': 'Lèiton Bàzzard', 'Sears Crossing': 'Sìrs Cròssing', 'Bridego': 'Brìdigo', 'Leatherslade Farm': 'Lèderslèid Farm', 'Leatherslade': 'Lèderslèid', 'Buckinghamshire': 'Bàckingamshir', 'Oakley': 'Òukli', 'Brill': 'Bril', 'Aylesbury': 'Èilsberi', 'Bournemouth': 'Bòrnmut', 'Wandsworth': 'Uòndsuort', 'Winson Green': 'Uìnson Grin', 'Birmingham': 'Bèrmingam', 'Crewe': 'Cru', 'Carlisle': 'Carlàil', 'Adelaide': 'Àdeleid', 'Melbourne': 'Mèlbern', 'Rio de Janeiro': 'Rìo de Ganèiro', 'Barbados': 'Barbàdos', 'Waterloo': 'Uoterlù', 'Scotland Yard': 'Scòtland Iàrd', 'Flying Squad': 'Flàing Scuòd', 'Up Special': 'Ap Spèscial', 'Ulster': 'Àlster', 'Interpol': 'Interpòl', 'Bruce Reynolds': 'Brus Rènolds', 'Reynolds': 'Rènolds', 'Gordon Goody': 'Gòrdon Gùdi', 'Goody': 'Gùdi', 'Buster Edwards': 'Bàster Èduards', 'Edwards': 'Èduards', 'Buster': 'Bàster', 'Charlie Wilson': 'Ciàrli Uìlson', 'Wilson': 'Uìlson', 'Roger Cordrey': 'Ròger Còrdri', 'Cordrey': 'Còrdri', 'Ronnie Biggs': 'Rònni Bigs', 'Biggs': 'Bigs', 'Jack Mills': 'Gek Mils', 'Mills': 'Mils', 'David Whitby': 'Dèivid Uìtbi', 'Whitby': 'Uìtbi', 'Tommy Butler': 'Tòmmi Bàtler', 'Butler': 'Bàtler', 'Jack Slipper': 'Gek Slìpper', 'Slipper': 'Slìpper', 'Brian Field': 'Bràian Fild', 'Lennie Field': 'Lènni Fild', 'Field': 'Fild', 'John Wheater': 'Gion Uìter', 'Wheater': 'Uìter', 'William Boal': 'Uìlliam Bòul', 'Boal': 'Bòul', 'John Daly': 'Gion Dèili', 'Daly': 'Dèili', 'Jimmy White': 'Gìmmi Uàit', 'White': 'Uàit', 'Tommy Wisbey': 'Tòmmi Uìsbi', 'Wisbey': 'Uìsbi', 'Bob Welch': 'Bob Uèlch', 'Jim Hussey': 'Gim Hàssi', 'Hussey': 'Hàssi', 'Roy James': 'Ròi Gèims', 'Edmund Davies': 'Èdmund Dèivis', 'Phil Collins': 'Fil Còllins', 'Monopoli': 'Monòpoli', 'Montréal': 'Montreàl'}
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
