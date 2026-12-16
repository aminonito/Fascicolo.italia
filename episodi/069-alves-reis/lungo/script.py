STYLE = "fascicolo"
CASE = "FASCICOLO N. 069 · 200.000 BANCONOTE VERE"
TITLE = "L'uomo che fece stampare 200.000 banconote vere: la truffa che ingannò il Portogallo (1925)"
CH = ["INTRO", "1 · IL PORTOGALLO DEL 1925", "2 · I PROTAGONISTI", "3 · LA SCALATA DI REIS", "4 · IL PIANO", "5 · LONDRA", "6 · IN CIRCOLAZIONE", "7 · LA SCOPERTA", "8 · IL PROCESSO", "9 · LA CAUSA DI LONDRA", "10 · COSA SUCCEDE DOPO", "11 · LE DOMANDE APERTE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Artur Virgílio Alves Reis': 'Àrtur Virgìlio Àlves Rèis', 'Alves Reis': 'Àlves Rèis', 'Reis': 'Rèis', 'José Bandeira': 'Gosè Bandèira', 'António Bandeira': 'Antònio Bandèira', 'Bandeira': 'Bandèira', 'Adolf Hennies': 'Àdolf Hènnis', 'Hennies': 'Hènnis', 'Karel Marang': 'Kàrel Màrang', 'Marang': 'Màrang', 'Sir William Waterlow': 'Sèr Uìlliam Uòterlou', 'Waterlow and Sons': 'Uòterlou end Sons', 'Waterlow': 'Uòterlou', 'Joh. Enschedé': 'Iòh Ènskede', 'Enschedé': 'Ènskede', 'Haarlem': 'Hàrlem', 'Ambaca': 'Ambàca', 'Luanda': 'Luànda', 'Banco de Portugal': 'Bànco de Portugàl', 'Banco Angola e Metrópole': 'Bànco Angòla e Metròpole', 'Metrópole': 'Metròpole', 'Angola': 'Angòla', 'Palacio do Menino de Ouro': 'Palàcio du Menìno de Òro', 'British Council': 'Brìtish Càunsil', 'Maria Luísa Jacobetti de Azevedo': 'Marìa Luìsa Giacobètti de Azevèdo', 'Henry Romer': 'Ènri Ròmer', 'O Século': 'U Sèculo', 'Vasco da Gama': 'Vàsco da Gàma', 'De La Rue': 'De La Rù', 'Lord Mayor': 'Lord Mèior', 'City': 'Sìti', 'Oxford': 'Òxford', 'New York': 'Niù Iòrk', 'António de Oliveira Salazar': 'Antònio de Olivèira Salazàr', 'Salazar': 'Salazàr', 'Cannes': 'Kann', 'escudos': 'escùdos', 'escudo,': 'escùdo,', 'Liberia': 'Libèria'}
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
