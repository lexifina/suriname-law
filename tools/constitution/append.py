"""Write grondwet/notes.json: the amendment notes of the official consolidation, and the spent transitional article.

Source: Grondwet van de Republiek Suriname (S.B. 1987 no. 116), gelijk zij luidt na de daarin aangebrachte wijziging
bij S.B. 1992 no. 38, as published by De Nationale Assemblee (dna.sr):
  https://www.dna.sr/media/vyjchhar/grondwet-suriname.pdf
Its footnotes ("Gew. bij S.B. 1992 no.38.", "Ingev. ...", "Vervallen ...") are attached to the article or heading
that carries the footnote number; each becomes one entry in "notes", verbatim.
Status: Artikel 182 ends the 1975 Constitution "bij het in werking treden van deze Grondwet"; Artikel 186 lid 3 fixes
that day as 30 October 1987, so Artikel 182 has done its work (spent) on that day.

Run from the repository root (stdlib Python; needs the pdftotext program, from poppler):
  python -X utf8 tools/constitution/append.py            fetch the PDF, write grondwet/notes.json, print the counts
"""
import json
import os
import re
import subprocess
import tempfile
import urllib.request

PDF = 'https://www.dna.sr/media/vyjchhar/grondwet-suriname.pdf'
PAGE = 'https://www.dna.sr/wetgeving/surinaamse-wetten/geldende-teksten-t-m-2005/grondwet-van-de-republiek-suriname/'
# one footnote marker sits on a line that the PDF's text layer merges with the previous article ("Vervallen.  Artikel 6317")
MERGED = {17: ['Artikel 63']}


def text():
    raw = urllib.request.urlopen(urllib.request.Request(PDF, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'g.pdf')
        open(p, 'wb').write(raw)
        subprocess.run(['pdftotext', '-layout', p, os.path.join(d, 'g.txt')], check=True)
        return open(os.path.join(d, 'g.txt'), encoding='utf8', errors='replace').read()


def notes(t):
    fn = {}
    for m in re.finditer(r'(?m)^\s*(\d{1,3})\s*(?:\n\s*)*((?:Gew\.|Ingev\.|Vervallen)[^\n]*)$', t):
        fn.setdefault(int(m.group(1)), re.sub(r'\s+', ' ', m.group(2)).strip())
    marks, exp = dict(MERGED), 1
    for line in t.split('\n'):
        s = line.strip()
        m = re.fullmatch(r'Artikel (\d+)([a-z]?)', s)
        if m:
            num, cand = m.group(1), None
            for k in range(1, len(num) + 1):
                a, rest = int(num[:k]), num[k:]
                if exp <= a <= exp + 3 and (rest == '' or int(rest) in fn):
                    cand = (a, rest)
                    break
            if cand:
                exp = cand[0] + 1
                if cand[1]:
                    marks.setdefault(int(cand[1]), []).append(f'Artikel {cand[0]}{m.group(2)}')
            continue
        m = re.fullmatch(r'(Preambule|HOOFDSTUK [IVXL]+|[A-Z]+ AFDELING|[A-Z][A-Z ,-]+?)(\d{1,3})', s)
        if m and int(m.group(2)) in fn:
            marks.setdefault(int(m.group(2)), []).append(m.group(1).strip())
    assert sorted(marks) == sorted(fn), (sorted(set(fn) ^ set(marks)))
    out = []
    for k in sorted(fn):
        for prov in marks[k]:
            out.append({'provision': prov.title() if prov.isupper() else prov, 'note': fn[k], 'source': PAGE})
    return out


def main():
    t = text()
    data = {
        'status': [{'provision': 'Artikel 182', 'state': 'spent', 'by': 'Artikel 182 and Artikel 186 lid 3 (entry into force)',
                    'date': '1987-10-30', 'source': PAGE,
                    'basis': 'own terms (the 1975 Constitution ceases when this Grondwet enters into force); date confirmed by '
                             'Artikel 186 lid 3 ("De Grondwet treedt alzo in werking op 30 oktober 1987") in the official text '
                             '(S.B. 1987 no. 116, as published by De Nationale Assemblee)'}],
        'notes': notes(t)}
    with open('grondwet/notes.json', 'w', encoding='utf8', newline='\n') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    print(len(data['notes']), 'notes,', len(data['status']), 'status')


if __name__ == '__main__':
    main()
