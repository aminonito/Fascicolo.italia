STYLE = "fascicolo"
CASE = "FASCICOLO N. 066 · IL PESCIVENDOLO E IL CALZOLAIO"
TITLE = "Il pescivendolo condannato a morte e il processo ammesso ingiusto 50 anni dopo: Sacco e Vanzetti"
CH = ["INTRO", "1 · L'AMERICA DEL 1920", "2 · I PROTAGONISTI", "3 · LE DUE RAPINE", "4 · LA TRAPPOLA DEL GARAGE", "5 · IL PRIMO PROCESSO", "6 · DEDHAM, 1921", "7 · IL VERDETTO E IL MONDO", "8 · LA CONFESSIONE", "9 · IL 1927", "10 · CINQUANT'ANNI DOPO", "11 · LE DOMANDE APERTE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Fred Moore': 'Fred Mur', 'Moore': 'Mur', 'Webster Thayer': 'Uèbster Tèier', 'Thayer': 'Tèier', 'Frederick Katzmann': 'Frèdrik Càtsman', 'Katzmann': 'Càtsman', 'Frederick Parmenter': 'Frèdrik Pàrmenter', 'Parmenter': 'Pàrmenter', 'Madeiros': 'Madèiros', 'Alvan Fuller': 'Àlvan Fùller', 'Fuller': 'Fùller', 'Michael Dukakis': 'Màichel Ducàchis', 'Dukakis': 'Ducàchis', 'Michael Stewart': 'Màichel Stiùart', 'Stewart': 'Stiùart', 'Massachusetts': 'Massaciùsets', 'South Braintree': 'Sàut Brèintri', 'Bridgewater': 'Brìggiuoter', 'Brockton': 'Bròcton', 'Stoughton': 'Stòuton', 'Dedham': 'Dèdam', 'Charlestown': 'Ciàrlstaun', 'Slater and Morrill': 'Slèiter end Mòrril', 'Pearl Street': 'Pèrl Strit', 'Washington Street': 'Uòscinton Strit', 'Buick': 'Biùik', 'Mike Boda': 'Màik Bòda', 'Felix Frankfurter': 'Fìlix Frànkfurter', 'Frankfurter': 'Frànkfurter', 'Harvard': 'Hàrvard', 'William Proctor': 'Uìliam Pròctor', 'Proctor': 'Pròctor', 'William Thompson': 'Uìliam Tòmson', 'Thompson': 'Tòmson', 'Providence': 'Pròvidens', 'New Bedford': 'Niù Bèdford', 'Joe Morelli': 'Giò Morèlli', 'Atlantic Monthly': 'Atlàntic Mànthli', 'Abbott Lawrence Lowell': 'Àbbot Lòrens Lòuel', 'Lowell': 'Lòuel', 'MIT': 'Èm Ai Ti', 'Samuel Stratton': 'Sèmiuel Stràtton', 'Robert Grant': 'Ròbert Grant', 'Upton Sinclair': 'Àpton Sinclèr', 'Sinclair': 'Sinclèr', 'Gutzon Borglum': 'Gùtzon Bòrglum', 'Rushmore': 'Ràshmor', 'Anatole France': 'Anatòl Frans', 'Albert Einstein': 'Àlbert Àinstain', 'Marie Curie': 'Marì Curì', 'Thomas Mann': 'Tòmas Man', 'George Bernard Shaw': 'Giòrg Bèrnard Sciò', 'Dreyfus': 'Drèifus', 'Worcester': 'Uùster', 'Norfolk': 'Nòrfok', 'New York': 'Niù Iork', 'Boston': 'Bòston', 'Plymouth': 'Plìmut', 'Colt': 'Còlt', 'Celestino': 'Celestìno', 'Montaldo': 'Montàldo', 'Galleani': 'Galleàni', 'Salsedo': 'Salsèdo', 'Orciani': 'Orciàni', 'Berardelli': 'Berardèlli', 'Morelli': 'Morèlli', 'Villafalletto': 'Villafallètto', 'Torremaggiore': 'Torremaggiòre'}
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
