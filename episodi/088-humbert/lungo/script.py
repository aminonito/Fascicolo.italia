STYLE = "fascicolo"
CASE = "FASCICOLO N. 088 · LA CASSAFORTE VUOTA"
TITLE = "La donna che visse 20 anni di prestiti con una cassaforte vuota"
CH = ['INTRO', '1 · LA FRANCIA DEI MILIONI', '2 · LA RAGAZZA DI TOLOSA', '3 · LA FAMIGLIA HUMBERT', "4 · L'AMERICANO DEL TRENO", '5 · LA CASSAFORTE', '6 · LA VITA DA MILIONARI', '7 · I NIPOTI CRAWFORD', '8 · LE PRIME CREPE', '9 · IL 9 MAGGIO 1902', '10 · LA FUGA A MADRID', '11 · IL PROCESSO', '12 · DOPO LA CASSAFORTE', '13 · LE DOMANDE APERTE', '14 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Thérèse': 'Terès', 'Humbert': 'Umbèr', 'Frédéric': 'Federìc', 'Gustave Eiffel': 'Gustàv Eiffèl', 'Gustave': 'Gustàv', 'Eiffel': 'Eiffèl', 'Daurignac': 'Dorignàc', "d'Aurignac": 'dorignàc', 'Aurignac': 'Orignàc', 'Robert Henry Crawford': 'Ròbert Hènri Cròfford', 'Crawford': 'Cròfford', 'Henry': 'Hènri', 'Robert': 'Ròbert', 'Romain': 'Romèn', 'Émile': 'Emìl', 'Marie': 'Marì', 'Aussonne': 'Ossònn', 'avenue de la Grande-Armée': 'avenù de la Grand Armé', 'Grande-Armée': 'Grand Armé', 'Vives-Eaux': 'Viv-O', 'Melun': 'Melèn', 'Pierre Waldeck-Rousseau': 'Pièr Valdèc Russò', 'Waldeck-Rousseau': 'Valdèc Russò', 'Le Matin': 'Le Matèn', 'Crédit Lyonnais': 'Credì Lionè', 'Rennes': 'Renn', 'Broadway': 'Bròduei', 'Charles de Freycinet': 'Sciarl de Fressinè', 'Freycinet': 'Fressinè', 'Senna e Marna': 'Senna e Marna', 'Gers': 'Gèrs', 'Marcotte': 'Marcòtt', 'Mariotte': 'Mariòtt', 'Maurice Leblanc': 'Morìs Leblàn', 'Arsène Lupin': 'Arsèn Lupèn', 'Simone Signoret': 'Simòn Signorè', 'Imbert': 'Embèr', 'Henri Matisse': 'Anrì Matìss', 'Parayre': 'Parèr', 'Bizat': 'Bizà', 'Cattaui': 'Cattauì', 'Rente Viagère': 'Rant Viagèr', 'The Spectator': 'De Spèctetor', 'Spectator': 'Spèctetor', 'Atlas Obscura': 'Àtlas Obscùra', 'Konbini': 'Konbinì', 'Matt Smith': 'Mat Smìt', 'Smith': 'Smìt', 'Greffulhe': 'Grefùi', 'Regnier': 'Regnié', 'Bismarck': 'Bìsmarc', 'Bazaine': 'Bazèn', 'Metz': 'Mess', 'Détective': 'Detectìv', 'J. France': 'Gì Frans', 'Criminocorpus': 'Criminocòrpus', 'Jules Moy': 'Giùl Muà', 'Vincent Hyspa': 'Vensàn Ispà', 'coffre-fort aux faux Crawford': 'còfr for o fo Cròfford', 'Star Academy': 'Star Accàdemi', 'Assemblea nazionale': 'Assemblea nazionale', 'Madoff': 'Mèdof', 'Bernard': 'Bèrnard', 'Wikipedia': 'Uikipèdia', 'Chicago': 'Scicàgo', 'yacht': 'iòt', 'penny': 'pènni', 'Tolosa': 'Tolosa', 'Daurignac,': 'Dorignàc,', 'guardasigilli': 'guardasigilli', 'ISTAT': 'Ìstat'}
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
