STYLE = "fascicolo"
CASE = "FASCICOLO N. 097 · IL COLPO DEL SECOLO A BUENOS AIRES"
TITLE = "Il biglietto nella banca vuota: 19 milioni spariti, 23 ostaggi illesi"
CH = ['INTRO', "1 · L'EPOCA", '2 · I PROTAGONISTI', "3 · L'IDEA", '4 · LA PREPARAZIONE', '5 · IL 13 GENNAIO', '6 · LA TRATTATIVA', '7 · LA BANCA VUOTA', "8 · L'INDAGINE", '9 · IL PROCESSO', '10 · DOPO', '11 · LE DOMANDE', '12 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Luis Mario Vitette Sellanes': 'Luìs Màrio Vitètte Seiànes', 'Vitette': 'Vitètte', 'Fernando Araujo': 'Fernàndo Araùho', 'Araujo': 'Araùho', 'Sebastián García Bolster': 'Sebastiàn Garsìa Bòlster', 'García Bolster': 'Garsìa Bòlster', 'Bolster': 'Bòlster', 'Rubén Alberto': 'Rubèn Albèrto', 'José Julián Zalloecheverría': 'Hosè Huliàn Saioecevarrìa', 'Zalloecheverría': 'Saioecevarrìa', 'Buenos Aires Times': 'Buénos Àires Tàims', 'Buenos Aires': 'Buénos Àires', 'Acassuso': 'Acassùso', 'San Isidro': 'San Isìdro', 'Libertador': 'Libertadòr', 'Perú': 'Perù', 'Banco Río': 'Bànco Rìo', 'Río de la Plata': 'Rìo de la Plàta', 'Santander': 'Santandèr', 'Nación': 'Nasiòn', 'Infobae': 'Infobàe', 'Página/12': 'Pàhina dòce', 'Página': 'Pàhina', 'Tiempo Argentino': 'Tièmpo Arhentìno', 'Cronista': 'Cronìsta', 'Cadena': 'Cadèna', 'Perfil': 'Perfìl', 'Miguel Sileo': 'Mighèl Sìleo', 'Sileo': 'Sìleo', 'Grupo Halcón': 'Grùpo Alcòn', 'Halcón': 'Alcòn', 'Ramallo': 'Ramàscio', 'Alicia Di Tullio': 'Alìsia Di Tùllio', 'Enano': 'Enàno', 'Beto': 'Bèto', 'Palermo': 'Palèrmo', 'corralito': 'corralìto', 'Rodolfo Palacios': 'Rodòlfo Palàsios', 'Ariel Winograd': 'Arièl Uìnograd', 'Alex Zito': 'Àlex Zìto', 'Guillermo Francella': 'Ghigèrmo Francèlla', 'Diego Peretti': 'Diègo Perètti', 'Netflix': 'Nètfliks', 'Matías Gueilburt': 'Matìas Ghèilburt', 'Relatos salvajes': 'Relàtos salvàhes', 'El clan': 'El clàn', 'Paraguay': 'Paraguài', 'Uruguay': 'Uruguài', 'Montevideo': 'Montevidèo', 'jiu-jitsu': 'giugìtsu', 'Ingegnere': 'Ingegnère', 'Capital': 'Capitàl', 'Wikipedia': 'Uikipèdia', 'Otros Cines': 'Òtros Sìnes', 'Zito': 'Zìto'}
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
