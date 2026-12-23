FORMAT = "reel"
CASE = "FASCICOLO N. 083 · I GIUSTI GIUDICI"
SCENES = [
 [("Da [92|novantadue] anni la polizia belga cerca un quadro. E l'uomo sospettato morì dicendo: solo io so dov'è.", 0.3)],
 [("È del polittico dell'Agnello mistico dei [Van Eyck,|Van Èik,] finito nel [1432:|millequattrocentotrentadue:] un capolavoro colpito da tredici crimini.", 0.3)],
 [("Nella notte del dieci aprile [1934|millenovecentotrentaquattro] qualcuno porta via un pannello, i Giusti Giudici, e lascia un biglietto: preso alla Germania dal Trattato di [Versailles.|Versài.]", 0.3)],
 [("Poi arrivano le lettere al vescovo di Gand: un milione di franchi, o il quadro sarà distrutto.", 0.3)],
 [("A novembre un agente di cambio, [Arsène Goedertier,|Arsèn Gùdertir,] si sente male a un comizio. All'avvocato dice: solo io so dov'è. Nella sua scrivania, le copie delle lettere. Del quadro, nessuna traccia.", 0.3)],
 [("La storia completa, circa trenta minuti, è su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
