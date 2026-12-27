STYLE = "fascicolo"
CASE = "FASCICOLO N. 091 · LA TIARA DEL LOUVRE"
TITLE = "La corona d'oro «di 2.000 anni» fatta 2 anni prima a Odessa"
CH = ['INTRO', '1 · OLBIA E GLI SCITI', '2 · ODESSA, FINE OTTOCENTO', '3 · I PROTAGONISTI', '4 · LA COMMISSIONE', "5 · L'OGGETTO", '6 · IL VIAGGIO', '7 · IL LOUVRE COMPRA', '8 · I DUBBI', '9 · LA GUERRA DEI GIORNALI', '10 · 1903', '11 · LA PROVA', '12 · DOPO', '13 · LA TIARA OGGI', '14 · LE DOMANDE APERTE', '15 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Israel Rouchomovsky': 'Israèl Rucomòvski', 'Rouchomovsky': 'Rucomòvski', 'Schapschelle Hochmann': 'Sciapscèlle Hòcman', 'Leiba Hochmann': 'Lèiba Hòcman', 'Schapschelle': 'Sciapscèlle', 'Hochmann': 'Hòcman', 'Gokhman': 'Gòcman', 'Saitaferne': 'Saitafèrne', 'Olbia': 'Òlbia', 'Odessa Journal': 'Odèssa Giòrnal', 'Odessa': 'Odèssa', 'Louvre': 'Luvr', 'Adolf Furtwängler': 'Àdolf Furtvèngler', 'Furtwängler': 'Furtvèngler', 'Aleksandr Veselovsky': 'Aleksàndr Veselòvski', 'Veselovsky': 'Veselòvski', 'Lifschitz': 'Lìfsciz', 'Henri Rochefort': 'Anrì Rosciafòr', 'Rochefort': 'Rosciafòr', 'Intransigeant': 'Entransigiàn', 'Le Matin': 'Le Matèn', 'Albert Kaempfen': 'Albèr Kampfèn', 'Kaempfen': 'Kampfèn', 'Héron de Villefosse': 'Eròn de Vilfòs', 'Salomon Reinach': 'Salomòn Renàc', 'Bilder-Atlas': 'Bìlder Àtlas', 'Edmond de Rothschild': 'Edmòn de Ròtsciild', 'Carl Fabergé': 'Carl Fabergè', 'Fabergé': 'Fabergè', 'High Museum of Art': 'Hai Miùsium of Art', 'Herne': 'Hèrne', 'Israel Museum': 'Ìsrael Miùsium', 'British Museum': 'Brìtisc Miùsium', 'Wikipedia': 'Uikipèdia', 'Artnet': 'Àrtnet', 'Amusing Planet': 'Amiùsing Plànet', 'Historic Mysteries': 'Istòric Mìsteris', 'Gizmodo': 'Gizmòdo', 'Guinness': 'Ghìnnes', 'Archaeology': 'Arcaiòlogi', 'Mykolaiv': 'Mikolàiv', 'Kul Oba': 'Kul Obà', 'Chertomlyk': 'Ciortomlìk', 'The World Today': 'De Uòrld Tudèi', 'New York Times': 'Niù Iòrk Taims', 'Life': 'Laif', 'Antoine Compagnon': 'Antuàn Compagnòn', 'Wilhelm': 'Vìlhelm', 'Tel Aviv': 'Tel Avìv', 'Atlanta': 'Atlànta', 'Mileto': 'Milèto', 'Briseide': 'Brisèide', 'Agamennone': 'Agamennòne', 'Prussia': 'Prùssia', 'ISTAT': 'Ìstat', 'Gioconda': 'Giocònda'}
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
