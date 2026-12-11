"""Bettet alle Dateien aus medien/ als data:-URI in index.html ein und schreibt eine einzelne HTML-Datei.
Aufruf: python3 einbetten.py <ordner-mit-index.html> <ziel.html>
Dateien, die fehlen (z. B. ein Video, das die Kundin lokal auswählt), bleiben als relativer Pfad stehen."""
import base64, mimetypes, os, re, sys

ordner, ziel = sys.argv[1], sys.argv[2]
os.chdir(ordner)
html = open('index.html', encoding='utf-8').read()

def ersetze(m):
    pfad = m.group(1)
    if not os.path.exists(pfad):
        return m.group(0)
    typ = mimetypes.guess_type(pfad)[0]
    return 'data:%s;base64,%s' % (typ, base64.b64encode(open(pfad, 'rb').read()).decode())

open(ziel, 'w', encoding='utf-8').write(re.sub(r'(medien/[A-Za-z0-9_.-]+)', ersetze, html))
print(ziel, round(os.path.getsize(ziel) / 1e6, 1), 'MB')
