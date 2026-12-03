#!/usr/bin/env python3
"""Plik zbiorczy z pełnymi tekstami ofert: dopisywanie, odczyt jednej oferty, kontrola.

Użycie: python3 -I oferty_zbiorcze.py <polecenie> PLIK [argumenty]

  add PLIK ID --firma F --tytul T --adres URL [--portal P] [--wazna DD.MM.RRRR|nieznana]
      [--pobrano RRRR-MM-DD] [--status "brak"] < tekst_oferty
        Dopisuje blok na koniec pliku. Tekst oferty czytany ze standardowego wejścia, bez zmian.
        Odmawia: duplikat ID, linia tekstu zaczynająca się od "===", pusty tekst, pusty adres.
  get PLIK ID            Wypisuje jeden blok (nagłówek, metadane, tekst).
  text PLIK ID           Wypisuje sam tekst oferty (bez metadanych).
  list PLIK              Jedna linia na ofertę: ID | firma | tytuł | ważna do | pobrano | status CV | adres.
  check PLIK             Kontrola struktury, unikalności ID i niepustego adresu; kod wyjścia 0 = poprawny.
  status PLIK ID WARTOSC Ustawia wiersz "Status CV" w bloku.
  remove PLIK ID         Usuwa blok.
  copy ZRODLO CEL ID...  Kopiuje bloki między plikami bez zmian tekstu (pomija ID już w CEL);
                         w kopii ustawia "Status CV: brak".

Blok:
  === <ID> | <Firma> | <Tytuł> ===
  Portal: ...
  Adres: ...
  Ważna do: DD.MM.RRRR | nieznana
  Pobrano: RRRR-MM-DD
  Status CV: brak | wygenerowane RRRR-MM-DD
  ---
  <tekst oferty>
  === KONIEC <ID> ===
"""
import argparse, fcntl, os, re, sys, contextlib

for _s in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding='utf-8')
    except Exception:
        pass

HDR = re.compile(r'^=== (?P<id>[^ |]+) \| (?P<firma>.*?) \| (?P<tytul>.*) ===$')
END = re.compile(r'^=== KONIEC (?P<id>[^ |]+) ===$')
META = ['Portal', 'Adres', 'Ważna do', 'Pobrano', 'Status CV']


def die(msg, code=2):
    print('BŁĄD: ' + msg, file=sys.stderr)
    sys.exit(code)


@contextlib.contextmanager
def lock(path):
    d = os.path.abspath(path) + '.lock'
    with open(d, 'w') as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def read_lines(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as f:
        return f.read().split('\n')


def parse(lines):
    """Zwraca (bloki, błędy). Blok: dict id, firma, tytul, start, koniec (indeksy linii), meta, tekst."""
    blocks, errors = [], []
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        if ln.strip() == '':
            i += 1
            continue
        m = HDR.match(ln)
        if not m:
            errors.append(f'linia {i+1}: poza blokiem lub zły nagłówek: {ln[:60]!r}')
            i += 1
            continue
        bid, start = m.group('id'), i
        meta, j = {}, i + 1
        while j < n and lines[j] != '---':
            k, _, v = lines[j].partition(':')
            k, v = k.strip(), v.strip()
            if k in META:
                meta[k] = v
            elif lines[j].strip():
                errors.append(f'{bid}: nieznany wiersz metadanych w linii {j+1}: {lines[j][:40]!r}')
            if HDR.match(lines[j]) or END.match(lines[j]):
                break
            j += 1
        if j >= n or lines[j] != '---':
            errors.append(f'{bid}: brak separatora "---" (blok od linii {start+1})')
            i = j if j > i else i + 1
            continue
        t0, j = j + 1, j + 1
        while j < n and not END.match(lines[j]) and not HDR.match(lines[j]):
            j += 1
        if j >= n or not END.match(lines[j]):
            errors.append(f'{bid}: brak znacznika końca (blok od linii {start+1})')
            i = j
            continue
        if END.match(lines[j]).group('id') != bid:
            errors.append(f'{bid}: znacznik końca innego ID w linii {j+1}')
        blocks.append(dict(id=bid, firma=m.group('firma'), tytul=m.group('tytul'), start=start,
                           koniec=j, meta=meta, tekst='\n'.join(lines[t0:j])))
        i = j + 1
    return blocks, errors


def check_struct(path):
    lines = read_lines(path)
    blocks, errors = parse(lines)
    seen = {}
    for b in blocks:
        if b['id'] in seen:
            errors.append(f"duplikat ID: {b['id']}")
        seen[b['id']] = 1
        for k in META:
            if k not in b['meta']:
                errors.append(f"{b['id']}: brak pola {k}")
        if 'Adres' in b['meta'] and not b['meta']['Adres'].strip():
            errors.append(f"{b['id']}: pusty adres")
        if not b['tekst'].strip():
            errors.append(f"{b['id']}: pusty tekst")
    return lines, blocks, errors


def render(b, meta=None, tekst=None):
    meta = meta or b['meta']
    out = [f"=== {b['id']} | {b['firma']} | {b['tytul']} ==="]
    out += [f'{k}: {meta.get(k, "")}' for k in META]
    out += ['---', b['tekst'] if tekst is None else tekst, f"=== KONIEC {b['id']} ==="]
    return '\n'.join(out)


def write_blocks(path, blocks_text):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(blocks_text) + ('\n' if blocks_text else ''))
    os.replace(tmp, path)


def load_texts(path):
    lines, blocks, errors = check_struct(path)
    if errors:
        die('plik zbiorczy niepoprawny: ' + '; '.join(errors[:5]), 3)
    return blocks


def clean(s):
    return re.sub(r'\s+', ' ', s.replace(' | ', ' / ').replace('|', '/')).strip()


def cmd_add(a):
    if not re.fullmatch(r'[^ |]+', a.id):
        die('ID bez spacji i znaku |')
    if not a.adres.strip():
        die('adres oferty jest obowiązkowy (--adres URL)')
    tekst = sys.stdin.read().replace('\r\n', '\n').strip('\n')
    if not tekst.strip():
        die('pusty tekst oferty')
    for i, ln in enumerate(tekst.split('\n')):
        if ln.startswith('==='):
            die(f'tekst oferty zawiera linię zaczynającą się od "===" (linia {i+1}); nie dopisuję')
    with lock(a.plik):
        blocks = load_texts(a.plik) if os.path.exists(a.plik) else []
        if any(b['id'] == a.id for b in blocks):
            die(f'duplikat ID: {a.id}')
        meta = {'Portal': a.portal, 'Adres': a.adres.strip(), 'Ważna do': a.wazna, 'Pobrano': a.pobrano, 'Status CV': a.status}
        nb = dict(id=a.id, firma=clean(a.firma), tytul=clean(a.tytul), meta=meta, tekst=tekst)
        texts = [render(b) for b in blocks] + [render(nb)]
        write_blocks(a.plik, texts)
    print(f'dopisano {a.id}; ofert w pliku: {len(texts)}')


def find(blocks, bid):
    for b in blocks:
        if b['id'] == bid:
            return b
    die(f'brak ID w pliku: {bid}', 4)


def cmd_get(a):
    print(render(find(load_texts(a.plik), a.id)))


def cmd_text(a):
    print(find(load_texts(a.plik), a.id)['tekst'])


def cmd_list(a):
    for b in load_texts(a.plik):
        m = b['meta']
        print(f"{b['id']} | {b['firma']} | {b['tytul']} | {m.get('Ważna do','')} | {m.get('Pobrano','')} | {m.get('Status CV','')} | {m.get('Adres','')}")


def cmd_check(a):
    lines, blocks, errors = check_struct(a.plik)
    if errors:
        for e in errors:
            print('BŁĄD: ' + e)
        sys.exit(1)
    print(f'OK: {len(blocks)} ofert, ID unikalne, każdy początek ma koniec')


def cmd_status(a):
    with lock(a.plik):
        blocks = load_texts(a.plik)
        b = find(blocks, a.id)
        b['meta']['Status CV'] = a.wartosc
        write_blocks(a.plik, [render(x) for x in blocks])
    print(f'{a.id}: Status CV = {a.wartosc}')


def cmd_remove(a):
    with lock(a.plik):
        blocks = load_texts(a.plik)
        find(blocks, a.id)
        write_blocks(a.plik, [render(x) for x in blocks if x['id'] != a.id])
    print(f'usunięto {a.id}')


def cmd_copy(a):
    src = load_texts(a.zrodlo)
    with lock(a.cel):
        dst = load_texts(a.cel) if os.path.exists(a.cel) else []
        have = {b['id'] for b in dst}
        added, skipped = [], []
        out = [render(b) for b in dst]
        for bid in a.ids:
            b = find(src, bid)
            if bid in have:
                skipped.append(bid)
                continue
            meta = dict(b['meta']); meta['Status CV'] = 'brak'
            out.append(render(b, meta=meta))
            added.append(bid)
        write_blocks(a.cel, out)
    print(f'skopiowano: {len(added)} ({", ".join(added)}); pominięto (już w pliku): {len(skipped)}')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('add'); s.add_argument('plik'); s.add_argument('id')
    s.add_argument('--firma', required=True); s.add_argument('--tytul', required=True)
    s.add_argument('--portal', default='inny'); s.add_argument('--adres', required=True)
    s.add_argument('--wazna', default='nieznana'); s.add_argument('--pobrano', default='')
    s.add_argument('--status', default='brak'); s.set_defaults(f=cmd_add)
    for name, f in (('get', cmd_get), ('text', cmd_text), ('remove', cmd_remove)):
        s = sp.add_parser(name); s.add_argument('plik'); s.add_argument('id'); s.set_defaults(f=f)
    for name, f in (('list', cmd_list), ('check', cmd_check)):
        s = sp.add_parser(name); s.add_argument('plik'); s.set_defaults(f=f)
    s = sp.add_parser('status'); s.add_argument('plik'); s.add_argument('id'); s.add_argument('wartosc'); s.set_defaults(f=cmd_status)
    s = sp.add_parser('copy'); s.add_argument('zrodlo'); s.add_argument('cel'); s.add_argument('ids', nargs='+'); s.set_defaults(f=cmd_copy)
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
