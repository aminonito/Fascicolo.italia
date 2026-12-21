STYLE = "fascicolo"
CASE = "FASCICOLO N. 078 · LE CORNICI VUOTE"
TITLE = "I 2 finti poliziotti che rubarono 13 capolavori in 81 minuti"
CH = ["INTRO", "1 · UN PALAZZO VENEZIANO A BOSTON", "2 · I PROTAGONISTI", "3 · UN MUSEO SENZA DIFESE", "4 · LA NOTTE DI SAN PATRIZIO", "5 · OTTANTUNO MINUTI", "6 · LA MATTINA DOPO", "7 · L'INDAGINE", "8 · NESSUN PROCESSO", "9 · LA SVOLTA DEL 2013", "10 · LE CORNICI VUOTE", "11 · LE DOMANDE APERTE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Isabella Stewart Gardner': 'Isabèlla Stiùart Gàrdner', 'Isabella Stewart': 'Isabèlla Stiùart', 'John Lowell Gardner': 'Gion Lòuel Gàrdner', 'Gardner': 'Gàrdner', 'Jack': 'Gec', 'Back Bay': 'Bèc Bèi', 'Palazzo Barbaro': 'Palàzzo Bàrbaro', 'John Singer Sargent': 'Gion Sìnger Sàrgent', 'Anders Zorn': 'Ànders Zorn', 'Bernard Berenson': 'Bernàrd Bèrenson', 'Harvard': 'Hàrvard', 'Johannes Vermeer': 'Iohànnes Vermìr', 'Vermeer': 'Vermìr', 'Delft': 'Delft', 'Fens': 'Fens', 'Willard Sears': 'Uìllard Sìrs', 'Fenway Court': 'Fènuei Cort', 'New York Times': 'Niù Iòrk Tàims', 'New York': 'Niù Iòrk', 'Rick Abath': 'Ric Èibat', 'Abath': 'Èibat', 'Randy Hestand': 'Rèndi Èstand', 'Hestand': 'Èstand', 'Anne Hawley': 'Ann Hòli', 'Hawley': 'Hòli', 'FBI': 'effe bi ài', 'Geoffrey Kelly': 'Gèffri Kèlli', 'Kelly': 'Kèlli', 'Rembrandt': 'Rèmbrant', 'Édouard Manet': 'Eduàr Manè', 'Manet': 'Manè', 'Edgar Degas': 'Edgàr Degà', 'Degas': 'Degà', 'Chez Tortoni': 'Sce Tortonì', 'Govert Flinck': 'Gòvert Flink', 'Flinck': 'Flink', 'Shang': 'Sciang', 'Palace Road': 'Pèlas Ròud', 'Boston Globe': 'Bòston Glòub', 'Boston Herald': 'Bòston Hèrald', 'Boston': 'Bòston', 'IRA': 'Ira', 'James Bulger': 'Gèims Bàlger', 'Brooklyn': 'Brùclin', 'Connecticut': 'Connèticat', 'New England': 'Niù Ìngland', 'Thirteen Perfect Fugitives': 'Tèrtin Pèrfect Fiùgitivs', 'yacht': 'iòt', 'CBS': 'ci bi es', 'Associated Press': 'Assòsieited Press', 'Botticelli': 'Botticèlli', 'Reno': 'Rìno', 'Nevada': 'Nevàda', 'Monk': 'Monk', 'Last Seen': 'Last Sìn', 'WBUR': 'vu bi u erre', 'Netflix': 'Nètflix', 'This Is a Robbery': 'Dis is a Ròbberi', 'Willard': 'Uìllard'}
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
