FORMAT = "reel"
CASE = "FASCICOLO N. 093 · LA BOLLA DI JOHN LAW"
SCENES = [
 [("Un giocatore d'azzardo condannato a morte a Londra per un duello, diventa il padrone dei soldi di Francia.", 0.3)],
 [("Si chiama [John Law.|Gion Lò.] Nel [1716|millesettecentosedici] convince il reggente a fargli aprire una banca che stampa biglietti di carta.", 0.3)],
 [("Poi lancia una compagnia per la [Louisiana.|Luisiàna.] Le azioni partono da cinquecento lire tornesi e in un anno superano le diecimila.", 0.3)],
 [("A Parigi, nella via delle azioni, serve l'esercito per sgomberare la folla di notte. Nasce una parola nuova: milionario.", 0.3)],
 [("Ma nel [1720|millesettecentoventi] tutti vogliono indietro oro e argento. Le azioni crollano, i biglietti perdono valore.", 0.3)],
 [("A dicembre [Law|Lò] fugge dalla Francia quasi senza un soldo. Morirà povero a Venezia, nel [1729.|millesettecentoventinove.]", 0.3)],
 [("La storia completa, di circa trenta minuti, è su [YouTube:|Iutùb:] cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
