STYLE = "fascicolo"
CASE = "FASCICOLO N. 098 · LA BEFFA DELL'UOMO DI PILTDOWN"
TITLE = "Cranio umano, mandibola di orango: il fossile falso che ingannò la scienza per 41 anni"
CH = ['INTRO', "1 · L'EPOCA", '2 · I PROTAGONISTI', '3 · LA CAVA', '4 · IL 18 DICEMBRE 1912', '5 · I NUOVI PEZZI', '6 · I DUBBI', '7 · IL SECONDO SITO', '8 · IL TEST DEL FLUORO', '9 · LA SVOLTA DEL 1953', '10 · CHI È STATO', '11 · LA SCIENZA DEL 2016', '12 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Charles Dawson': 'Ciàrls Dòson', 'Dawson': 'Dòson', 'Dawsoni': 'Dosòni', 'dawsoni': 'dosòni', 'Arthur Smith Woodward': 'Àrtur Smìt Uùduard', 'Smith Woodward': 'Smìt Uùduard', 'Woodward': 'Uùduard', 'Pierre Teilhard de Chardin': 'Pièr Teiàr de Sciardèn', 'Teilhard de Chardin': 'Teiàr de Sciardèn', 'Teilhard': 'Teiàr', 'Arthur Keith': 'Àrtur Kìit', 'Keith': 'Kìit', 'Martin Hinton': 'Màrtin Hìnton', 'Hinton': 'Hìnton', 'Kenneth Oakley': 'Kènnet Òukli', 'Oakley': 'Òukli', 'Joseph Weiner': 'Giòsef Uàiner', 'Weiner': 'Uàiner', 'Wilfrid Le Gros Clark': 'Uìlfrid le Gro Clàrk', 'Le Gros Clark': 'le Gro Clàrk', 'David Waterston': 'Dèivid Uòterston', 'Waterston': 'Uòterston', "King's College": 'Kings Còllegg', 'Nature': 'Nèiciur', 'Gerrit Miller': 'Ghèrrit Mìller', 'Miller': 'Mìller', 'Marcellin Boule': 'Marselèn Bùl', 'Franz Weidenreich': 'Frànz Vàidenraich', 'Weidenreich': 'Vàidenraich', 'Raymond Dart': 'Rèimond Dàrt', 'Dart': 'Dàrt', 'Taung': 'Tàung', 'Piltdown': 'Pìltdaun', 'Barkham Manor': 'Bàrcam Mànor', 'Sussex': 'Sàssex', 'Heidelberg': 'Àidelberg', 'heidelbergensis': 'aidelberghènsis', 'Homo': 'Òmo', 'Eoanthropus': 'Eoàntropus', 'Manchester Guardian': 'Mànchester Gàrdian', 'Burlington House': 'Bèrlington Àus', 'Sheffield Park': 'Scèffild Pàrk', 'Fletching': 'Flècing', 'Royal Society Open Science': 'Ròial Sosàieti Òpen Sàiens', 'Royal Society': 'Ròial Sosàieti', 'Scientific American': 'Saientìfic Amèrican', 'Live Science': 'Làiv Sàiens', 'Geopop': 'Geopòp', 'PBS': 'pi bi ès', 'DNA': 'di enne a', 'TAC': 'tac', 'New York Times': 'Niù Iòrk Tàims', 'Gavin de Beer': 'Gàvin de Bìr', 'Isabelle De Groote': 'Isabèl de Gròte', 'De Groote': 'de Gròte', 'John Moores': 'Giòn Mùrs', 'Liverpool': 'Lìverpul', 'Chris Stringer': 'Cris Strìnger', 'Stringer': 'Strìnger', 'Borneo': 'Bòrneo', 'Sarawak': 'Saràuak', 'Arthur Conan Doyle': 'Àrtur Cònan Dòil', 'Conan Doyle': 'Cònan Dòil', 'Sherlock Holmes': 'Shèrlok Hòlms', 'Hastings': 'Hèistings', 'Darwin': 'Dàruin', 'Stegodon': 'Stègodon', 'Swanscombe': 'Suònscom', 'Avvenire': 'Avvenìre', 'Focus': 'Fòcus', 'Smithsonian': 'Smitsònian', 'Giava': 'Giàva', 'Novecento': 'Novecènto', 'Ottocento': 'Ottocènto'}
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
