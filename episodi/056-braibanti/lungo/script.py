STYLE = "fascicolo"
CASE = "FASCICOLO N. 056 · IL CASO BRAIBANTI"
TITLE = "Lo studioso di formiche condannato a 9 anni per plagio"
CH = ["INTRO", "1 · IL CODICE ROCCO", "2 · IL RAGAZZO DI FIORENZUOLA", "3 · IL TORRIONE", "4 · ROMA, 1962", "5 · LA DENUNCIA", "6 · QUINDICI MESI", "7 · IL PROCESSO", "8 · LA SENTENZA", "9 · GLI INTELLETTUALI", "10 · APPELLO E CASSAZIONE", "11 · 1981", "12 · DOPO", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Oscar': 'Òscar', 'Wilde': 'Uàild', 'Wilde,': 'Uàild,', 'plagium': 'plàgium', 'mirmecologo,': 'mirmecòlogo,', 'Eco,': 'Èco,', 'Eco': 'Èco', 'Bacchelli,': 'Bacchèlli,', 'Bacchelli': 'Bacchèlli', 'Amelio': 'Amèlio', 'Ippolito': 'Ippòlito', 'elettroshock': 'elettrosciòc', 'Assise,': 'Assìse,', 'Assise': 'Assìse', 'Ottavia,': 'Ottàvia,', 'Ottavia': 'Ottàvia', 'Arda,': 'Àrda,', 'Arda.': 'Àrda.', 'Arda': 'Àrda', 'Sylvano,': 'Silvàno,', 'Sylvano': 'Silvàno', 'Romagnosi': 'Romagnòsi', 'Gelmetti.': 'Gelmètti.', 'Musatti.': 'Musàtti.', 'Morante.': 'Morànte.', 'Volterra.': 'Voltèrra.', 'Feltrinelli.': 'Feltrinèlli.', 'Zanardelli,': 'Zanardèlli,', 'Zanardelli.': 'Zanardèlli.', 'Rocco.': 'Ròcco.', 'Rocco,': 'Ròcco,', 'Rocco': 'Ròcco', 'Bussotti': 'Bussòtti', 'Bussotti,': 'Bussòtti,', 'Sanfratello': 'Sanfratèllo', 'Sanfratello.': 'Sanfratèllo.', 'Sanfratello,': 'Sanfratèllo,', 'Sanfratello:': 'Sanfratèllo:', 'Toscani': 'Toscàni', 'Toscani.': 'Toscàni.', 'Toscani,': 'Toscàni,', 'Bompiani.': 'Bompiàni.', 'Pannella,': 'Pannèlla,', 'Pannella.': 'Pannèlla.', 'Pannella': 'Pannèlla', 'Ferrara,': 'Ferràra,', 'insulinico,': 'insulìnico,', 'Fiorenzuola': 'Fiorenzuòla', 'Fiorenzuola.': 'Fiorenzuòla.'}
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
