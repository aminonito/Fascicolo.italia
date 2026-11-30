# Elementi grafici del caso 037 (Sophia Loren e il fisco: 17 giorni nel carcere di Caserta nel 1982, Cassazione 2013).
# Persone come sagome stilizzate: nessuna foto, nessun ritratto, nessun logo.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "036-morgantina"))
from mor import *
import mor, fx

WPL.update({"Roma": (12.50, 41.90), "Fiumicino": (12.25, 41.79), "Caserta": (14.33, 41.07), "Pozzuoli": (14.12, 40.82), "Napoli": (14.25, 40.85),
            "Ginevra": (6.14, 46.20), "Parigi": (2.35, 48.86), "Sèvres": (2.21, 48.82), "Città del Messico": (-99.13, 19.43), "Los Angeles": (-118.24, 34.05),
            "Milano": (9.19, 45.46), "New York": (-74.0, 40.71)})

def cover_folder37(w=520):
    h = int(w * 0.78); im = paper(w, h, (196, 160, 104), 44, 0.6); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, w - 30, h - 30], outline=(120, 90, 50, 255), width=3)
    d.text((w / 2, h * .28), "FASCICOLO N. 037", font=font(TYPE, int(w * .07)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .50), "LA DIVA IN CELLA", font=font(SERIF, int(w * .075)), fill=INK + (255,), anchor="mm")
    d.text((w / 2, h * .66), "POZZUOLI · CASERTA · CASSAZIONE", font=font(TYPE, int(w * .042)), fill=(90, 70, 50, 255), anchor="mm")
    recon_label(d, w, h)
    return im
