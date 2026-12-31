STYLE = "fascicolo"
CASE = "FASCICOLO N. 099 · IL CAMERIERE CHE RUBAVA NEI MUSEI"
TITLE = "Il cameriere che rubò 239 opere d'arte e le teneva in camera: il caso Breitwieser"
CH = ['INTRO', "1 · L'EPOCA", '2 · I PROTAGONISTI', '3 · IL PRIMO FURTO', '4 · IL METODO', '5 · LA COLLEZIONE', '6 · I GRANDI COLPI', '7 · IL PRIMO AVVERTIMENTO', '8 · LUCERNA 2001', '9 · LA MADRE E IL CANALE', "10 · L'INDAGINE", '11 · I PROCESSI', '12 · DOPO IL CARCERE', '13 · LE DOMANDE APERTE', '14 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Stéphane Breitwieser': 'Stefàn Bràitvìser', 'Robert Breitwieser': 'Robèr Bràitvìser', 'Mireille Breitwieser': 'Mirèi Bràitvìser', 'Breitwieser': 'Bràitvìser', 'Stéphane': 'Stefàn', 'Anne-Catherine Kleinklaus': 'Ann Caterìn Klàinklaus', 'Kleinklaus': 'Klàinklaus', 'Mireille': 'Mirèi', 'Eschentzwiller': 'Èscentsvìller', 'Mulhouse': 'Mulùs', 'Thann': 'Tann', 'Gruyères': 'Gruièr', 'Christian Wilhelm Ernst Dietrich': 'Krìstian Vìlhelm Èrnst Dìtrich', 'Rembrandt': 'Rèmbrant', 'Lucas Cranach': 'Lùcas Cranàc', 'Cranach': 'Cranàc', 'Pieter Brueghel': 'Pìter Bròighel', 'Brueghel': 'Bròighel', 'Antoine Watteau': 'Antuàn Vattò', 'Watteau': 'Vattò', 'François Boucher': 'Fransuà Busciè', 'Boucher': 'Busciè', 'Corneille de Lyon': 'Cornèi de Liòn', 'Blois': 'Bluà', 'Loira': 'Luàra', 'Montpellier': 'Monpeliè', 'Baden-Baden': 'Bàden Bàden', 'Cleves': 'Clèves', 'Tribschen': 'Trìbscen', 'Richard Wagner': 'Rìcard Vàgner', 'Wagner': 'Vàgner', 'Esther Jaeger': 'Èster Iègher', 'Erich Eisner': 'Èric Àisner', 'Hans Furer': 'Hans Fùrer', 'swissinfo': 'suìssinfo', 'Irish Times': 'Àirish Tàims', 'New York Times': 'Niu Iòrk Tàims', 'Moscow Times': 'Mòscou Tàims', 'Times': 'Tàims', 'Daily Beast': 'Dèili Bìst', 'Le Temps': 'le Tan', 'Guardian': 'Gàrdian', 'The Collector': 'de Collèctor', 'The Art Newspaper': 'di Art Niùspeiper', 'Hyperallergic': 'Haiperallèrgic', 'Associated Press': 'Assòsieited Press', 'CBC': 'ci bi ci', 'Michael Finkel': 'Màicol Fìnkel', 'Finkel': 'Fìnkel', 'The Art Thief': 'di Art Tìf', 'Knopf': 'Knòpf', 'Vincent Noce': 'Vensàn Nòs', 'Noce': 'Nòs', 'La collection égoïste': 'la collecsiòn egoìst', 'Libération': 'Liberasiòn', 'France Soir': 'Frans Suàr', 'Georg Petel': 'Gheòrg Pètel', 'Rubens': 'Rùbens', 'Willem van Aelst': 'Vìllem van Alst', 'Thomas Henry': 'Tomà Anrì', 'Cherbourg': 'Scerbùr', 'Caen': 'Can', 'Emil Birchler': 'Èmil Bìrchler', 'Pascal Schultz': 'Pascàl Sciùlz', 'Joseph Moser': 'Giosèf Mosèr', 'Manon Brignol': 'Manòn Brignòl', 'Alexandra Smith': 'Alessàndra Smìt', 'Art Loss Register': 'Art Loss Règhister', 'Yves de Chazournes': 'Iv de Sciasùrn', 'Confessions': 'Confessiòn', "d'un voleur d'art": 'dan volèr dar', 'Marmoutier': 'Marmutiè', 'Saint-Louis': 'San Luì', 'eBay': 'ìbei', 'Strasburgo': 'Strasbùrgo', 'bugle': 'biùgol', 'horn': 'horn', 'Argovia': 'Argòvia', 'Rodano-Reno': 'Ròdano Reno', 'Furer': 'Fùrer', 'Jaeger': 'Iègher', 'Eisner': 'Àisner', 'Birchler': 'Bìrchler', 'Schultz': 'Sciùlz', 'Moser': 'Mosèr', 'Brignol': 'Brignòl', 'Petel': 'Pètel', 'Dietrich': 'Dìtrich', 'Chazournes': 'Sciasùrn', 'Libération,': 'Liberasiòn,'}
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
