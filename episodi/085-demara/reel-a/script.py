FORMAT = "reel"
CASE = "FASCICOLO N. 085 · IL FALSO CHIRURGO"
SCENES = [
 [("Un uomo che non ha mai studiato medicina opera dei feriti in guerra. E nessuno sospetta niente.", 0.3)],
 [("Corea, [1951.|millenovecentocinquantuno.] Il medico di una nave canadese si fa chiamare dottor [Joseph Cyr.|Giòsef Sir.] In realtà è un americano: [Fred Demara.|Fred Demàra.]", 0.3)],
 [("Era stato novizio e professore di psicologia. I documenti? Erano di un vero medico, un suo conoscente.", 0.3)],
 [("Di notte studia i manuali. Toglie un dente al comandante e un proiettile vicino al cuore di un soldato.", 0.3)],
 [("Lo tradiscono i giornali: in Canada il vero dottor [Cyr|Sir] scopre di essere in guerra senza essere mai partito.", 0.3)],
 [("Quando gli chiesero perché lo faceva, rispose: per pura furfanteria.", 0.3)],
 [("Storia completa su [YouTube,|Iutùb,] circa trenta minuti: cerca [Fascicolo|Fascìcolo] Italia e seguici.", 0.2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
