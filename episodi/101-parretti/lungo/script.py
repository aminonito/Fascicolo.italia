STYLE = "fascicolo"
CASE = "FASCICOLO N. 101 · IL CAMERIERE CHE COMPRÒ HOLLYWOOD"
TITLE = "Il cameriere che comprò la MGM per 1,2 miliardi di dollari: il caso Parretti"
CH = ['INTRO', "1 · L'EPOCA", '2 · IL PROTAGONISTA', '3 · LA SCALATA', "4 · L'ACQUISTO", '5 · DENTRO LO STUDIO', '6 · IL CROLLO', '7 · LA BANCA', '8 · I PROCESSI', "9 · COSA È SUCCESSO DOPO", '10 · LE VERSIONI', '11 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Metro-Goldwyn-Mayer': 'Mètro Gòldin Mèier', 'MGM-Pathé Communications': 'Emme Gi Emme Patè Comiunichéiscions', 'Pathé Communications': 'Patè Comiunichéiscions', 'Pathé Entertainment': 'Patè Entertéinment', 'Pathé Cinema': 'Patè Cinemà', 'Pathé': 'Patè', 'MGM/UA': 'Emme Gi Emme Iu Ei', 'MGM': 'Emme Gi Emme', 'United Artists': 'Iunàited Àrtists', 'Crédit Lyonnais Bank Nederland': 'Credì Lionè Bènk Nèderland', 'Crédit Lyonnais': 'Credì Lionè', 'Crédit Agricole': 'Credì Agricòl', 'Giancarlo Parretti': 'Giancàrlo Parrètti', 'Parretti': 'Parrètti', 'Kirk Kerkorian': 'Kerk Kerkòrian', 'Kerkorian': 'Kerkòrian', 'Florio Fiorini': 'Flòrio Fiorìni', 'Fiorini': 'Fiorìni', 'Alan Ladd Junior': 'Àlan Lèd Giùnior', 'Alan Ladd': 'Àlan Lèd', 'Ladd': 'Lèd', 'Time Warner': 'Tàim Uòrner', 'Time': 'Tàim', 'Warner': 'Uòrner', 'Steve Ross': 'Stiv Ross', 'Stephen Chrystie': 'Stìven Crìsti', 'Blake Edwards': 'Bléik Èduards', 'Dustin Hoffman': 'Dàstin Hòffman', 'Sean Connery': 'Scion Cònneri', 'Timothy Dalton': 'Tìmoti Dòlton', 'James Bond': 'Géims Bond', 'Bond': 'Bond', 'GoldenEye': 'Góldenai', 'Thelma e Louise': 'Tèlma e Luìs', 'James Kanter': 'Géims Kànter', 'Kanter': 'Kànter', 'Frank Mancuso': 'Frènk Mancùso', 'Mancuso': 'Mancùso', 'Seven Network': 'Sèven Nètuork', 'News Corporation': 'Niùs Corporéiscion', 'Morgan Creek': 'Mòrgan Crìk', 'PolyGram': 'Pòligram', 'Fortune': 'Fòrciun', 'Menahem Golan': 'Mènahem Golàn', 'Yoram Globus': 'Iòram Glòbus', 'Cannon': 'Cànnon', 'Sasea': 'Sasèa', 'Winston Churchill': 'Uìnston Cèrcil', 'Churchill': 'Cèrcil', 'West Side Story': 'Uest Sàid Stòri', 'Rocky': 'Ròcki', 'Henry Kissinger': 'Hènri Kìssinger', 'Kissinger': 'Kìssinger', 'Gianni Agnelli': 'Giànni Agnèlli', 'John Dower': 'Giòn Dàuer', 'Los Angeles Times': 'Los Ènggeles Tàims', 'Los Angeles': 'Los Ènggeles', 'Hollywood': 'Òliud', 'Beverly Hills': 'Bèverli Hills', 'Rolls-Royce': 'Rols Róis', 'Las Vegas': 'Las Vègas', 'Liberia': 'Libèria', 'Amazon': 'Àmazon', 'LCL': 'Elle Ci Elle', 'Orvieto': 'Orvièto', 'Siracusa': 'Siracùsa', 'Ginevra': 'Ginèvra', 'Nederland': 'Nèderland', 'Picasso': 'Picàsso', 'FBI': 'Effe Bi I', 'SEC': 'Esse E Ci', 'Qintex': 'Chìntex'}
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
def PRE(t):
    from num2words import num2words
    def tm(m):
        h, mi = int(m.group(1)), int(m.group(2))
        sp = num2words(h, lang='it') + ("" if mi == 0 else " e " + num2words(mi, lang='it'))
        return f"[{m.group(0)}|{sp}]"
    t = re.sub(r"(?<![\[\d])\b(\d{1,2}):(\d{2})\b", tm, t)
    t = re.sub(r"(?<![\[\d])\b(\d{1,3}(?:\.\d{3})+)\b", lambda m: f"[{m.group(1)}|{num2words(int(m.group(1).replace('.', '')), lang='it')}]", t)
    return t
SCENES_H = [S(ch, PRE(t)) for ch, t, _ in SC]
SCENES = [p for _, p in SCENES_H]
HEADERS = [CH[h] for h, _ in SCENES_H]

def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
