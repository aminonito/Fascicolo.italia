STYLE = "fascicolo"
CASE = "FASCICOLO N. 100 · IL COMPUTER CHE ACCUSAVA"
TITLE = "Il computer sbagliava i conti: quasi 1.000 persone sotto processo. Lo scandalo Horizon"
CH = ['INTRO', "1 · L'EPOCA", '2 · I PROTAGONISTI', '3 · IL NUOVO SISTEMA', '4 · I CONTI CHE NON TORNANO', '5 · LE ACCUSE', '6 · I PRIMI DUBBI', '7 · LA CAUSA DEI 555', '8 · LE SENTENZE', '9 · LA TV E LA LEGGE', '10 · RISARCIMENTI E INCHIESTA', '11 · LE DOMANDE APERTE', '12 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Mr Bates vs The Post Office': 'Mìster Béits vérsus de Post Òffis', 'Bates e altri contro Post Office': 'Béits e altri contro Post Òffis', 'Justice for Subpostmasters Alliance': 'Giàstis for Sabpóstmasters Alàians', 'Criminal Cases Review Commission': 'Crìminal Chéisis Riviù Comìscion', 'Known Error Log': 'Nòun Èrror Log', 'Post Office': 'Post Òffis', 'Alan Bates': 'Àlan Béits', 'Bates': 'Béits', 'Seema Misra': 'Sìima Mìsra', 'Misra': 'Mìsra', 'Jo Hamilton': 'Giò Hàmilton', 'Hamilton': 'Hàmilton', 'Lee Castleton': 'Lii Càsselton', 'Castleton': 'Càsselton', 'Noel Thomas': 'Nòel Tòmas', 'Thomas': 'Tòmas', 'Janet Skinner': 'Giànet Skìnner', 'Skinner': 'Skìnner', 'Computer Weekly': 'Compiùter Uìkli', 'Rebecca Thomson': 'Rebècca Tòmson', 'Second Sight': 'Sècond Sàit', 'Peter Fraser': 'Pìter Fréiser', 'Fraser': 'Fréiser', 'Sir Wyn Williams': 'Sèr Uìn Uìliams', 'Paul Patterson': 'Pol Pàtterson', 'Patterson': 'Pàtterson', 'Operation Olympos': 'Operéiscion Òlimpos', 'ICL Pathway': 'Ai Si Èl Pàsuei', 'ICL': 'Ai Si Èl', 'Fujitsu': 'Fugìtsu', 'Horizon': 'Oràizon', 'Craig-y-Don': 'Crèig e Don', 'Llandudno': 'Clandìdno', 'Bridlington': 'Brìdlington', 'Anglesey': 'Ànglesi', 'Gaerwen': 'Gàiruen', 'Caernarfon': 'Carnàrvon', 'Bransholme': 'Brènsom', 'Hull': 'Hal', 'Surrey': 'Sàrri', 'South Warnborough': 'Sàus Uòrnboro', 'Hampshire': 'Hèmpscer', 'Yorkshire': 'Iòrkscer', 'Fenny Compton': 'Fènni Cómpton', 'Midlands': 'Mìdlands', 'Southwark': 'Sàdhark', 'Exeter': 'Èxeter', 'Law Gazette': 'Lò Gasèt', 'subpostmaster': 'sabpóstmaster', 'ITV': 'Ai Ti Vi', 'PBS': 'Pi Bi Es', 'Capture': 'Càpcer', 'Scozia': 'Scòzia'}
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
