STYLE = "fascicolo"
CASE = "FASCICOLO N. 094 · IL MISTERO DI LOUIS LE PRINCE"
TITLE = "L'uomo che girò un film di 2 secondi e sparì da un treno: il mistero di Louis Le Prince"
CH = ['INTRO', '1 · METZ E PARIGI', '2 · LEEDS', '3 · NEW YORK', '4 · LA CAMERA', '5 · IL GIARDINO', '6 · LA PROIEZIONE', '7 · IL TRENO', '8 · LE RICERCHE', '9 · EDISON', '10 · LA CAUSA', '11 · LE IPOTESI', '12 · IL RICONOSCIMENTO', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Louis Aimé Augustin Le Prince': 'Luì Emè Ogüstèn Le Prèns', 'Louis Le Prince': 'Luì Le Prèns', 'Le Prince': 'Le Prèns', 'Louis Daguerre': 'Luì Dagèr', 'Daguerre': 'Dagèr', 'Louis': 'Luì', 'Augustin': 'Ogüstèn', 'Gus': 'Gas', 'Metz': 'Mess', 'rue Saint Georges': 'ru Sen Giòrg', 'Wikipedia': 'Uikipèdia', 'History Hit': 'Ìstori Hit', 'History Today': 'Ìstori Tudèi', 'Times Higher Education': 'Tàims Hàier Educhèiscion', 'Daily Beast': 'Dèili Bìst', 'Free Beacon': 'Frì Bìcon', 'Christian Science Monitor': 'Crìstian Sàiens Mònitor', 'TIME': 'Tàim', 'Whitley Partners': 'Uìtli Pàrtners', 'Whitley': 'Uìtli', 'Leeds': 'Lìds', 'Lizzie': 'Lìzi', 'Elizabeth': 'Elìsabet', 'John': 'Gion', 'Joseph': 'Giòsef', 'Sarah': 'Sèra', 'Harriet Hartley': 'Hèriet Hàrtli', 'Adolphe': 'Adòlf', 'Albert': 'Albèr', 'Roundhay': 'Ràundei', 'Oakwood Grange': 'Òcud Grèinj', 'Robert-Houdin': 'Robèr Udèn', 'Park Square': 'Park Scuèr', 'Bradford': 'Bràdford', 'Gladstone': 'Glàdston', 'Vittoria': 'Vittòria', 'New York': 'Niu Iòrk', 'Washington Heights': 'Uòscinton Hàits', 'Washington': 'Uòscinton', 'Chicago': 'Scicàgo', 'Trudaine': 'Trudèn', 'Woodhouse Lane': 'Uùdhaus Lèin', 'Frederic Mason': 'Frèderic Mèison', 'James Longley': 'Gèims Lònglei', 'Longley': 'Lònglei', 'Mason': 'Mèison', 'Science Museum': 'Sàiens Miusìum', 'Irfan Shah': 'Ìrfan Scià', 'Shah': 'Scià', 'Morris-Jumel Mansion': 'Mòrris Giùmel Mènscion', 'Manhattan': 'Menhàttan', 'Scotland Yard': 'Scòtland Iàrd', 'Paul Fischer': 'Pòl Fìscer', 'Fischer': 'Fìscer', 'Thomas Edison': 'Tòmas Èdison', 'Edison': 'Èdison', 'kinetograph': 'chinètograf', 'The Sun': 'De San', 'Lumière': 'Lumièr', 'American Mutoscope Company': 'Amèrican Miùtoscop Càmpani', 'Columbia University': 'Colòmbia Iunivèrsiti', 'Fire Island': 'Fàier Àiland', 'E. K. Scott': 'I Chei Scòt', 'Scott': 'Scòt', 'Jacques Deslandes': 'Giàc Delànd', 'Léo Sauvage': 'Leò Sovàg', 'Sauvage': 'Sovàg', 'Jean Mitry': 'Gian Mitrì', 'Mitry': 'Mitrì', 'Christopher Rawlence': 'Crìstofer Ròlens', 'Rawlence': 'Ròlens', 'The Missing Reel': 'De Mìssing Rìl', 'The First Film': 'De Fèrst Film', 'David Nicholas Wilkinson': 'Dèivid Nìcolas Uìlkinson', 'Lipsia': 'Lìpsia', 'Bonn': 'Bonn', 'Digione': 'Digióne', 'Borgogna': 'Borgógna'}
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
