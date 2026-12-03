#!/usr/bin/env python3
"""Deterministic lint for a CV (HTML, optionally with the PDF it was printed to). Prints findings; you decide.

Usage:
  python3 -I lint_cv.py CV.html [CV.pdf] [--tailored] [--parity OTHER.html]

  --tailored        CV tailored to an offer. Adds the length limits of the first generator version
                    (summary 3-5 sentences, Key Achievements 3-5 lines) and restricts the problem->solution
                    mechanism (.prob) to the "Main Achievements and Projects" blocks of main jobs.
                    Without the flag (source/master CV) there are no length limits and .prob is allowed in any
                    experience entry, but never in summary, pills, Key Achievements, sidebar, footer or the
                    Technologies line.
  --parity OTHER    compare element counters with the other-language file (PL <-> EN) and flag differences.

Checks: balanced HTML, unused CSS classes, lang/title, emoji and arrows, personal pronouns, bullets starting
with 'To', placeholders, long dashes outside Key Achievements, summary (numbers, dash), pills (count, digits,
2-3 phrases), .kw labels without colon, duplicate tags, Technologies line vs tags, letter-spacing, odd
characters in PDF text, and .prob (placement, semicolon, capital letter, digits, possible finite verbs,
forbidden zones). The length of a problem phrase is not checked.
Findings are marked with '!'. The last line is 'FINDINGS: n'; the exit code is 1 when n > 0.
The EN pronoun check is meant for English CVs; the Polish -ano/-ono check for Polish ones.
"""
import argparse, collections, html, re, subprocess, sys
from html.parser import HTMLParser

ap = argparse.ArgumentParser()
ap.add_argument('html'); ap.add_argument('pdf', nargs='?')
ap.add_argument('--tailored', action='store_true')
ap.add_argument('--parity', metavar='OTHER')
a = ap.parse_args()
s = open(a.html, encoding='utf-8').read()
VOID = {'meta', 'br', 'link', 'img', 'hr', 'input'}
N = 0  # number of findings


def flag(msg):
    global N
    N += 1
    print('  !', msg)


class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.cls = []; self.err = []
        self.classes = collections.Counter(); self.probs = []
        self.cur_group = None; self.in_gh = False; self.gh = ''
    def handle_starttag(self, t, attrs):
        cl = set()
        for k, v in attrs:
            if k == 'class':
                cl = set(v.split())
                for c in cl: self.classes[c] += 1
        if t in VOID: return
        if t == 'div' and 'job' in cl: self.cur_group = None
        if t == 'li' and 'group-head' in cl: self.in_gh = True; self.gh = ''
        if t == 'em' and 'prob' in cl:
            self.probs.append((set().union(*self.cls) if self.cls else set(), self.cur_group))
        self.stack.append(t); self.cls.append(cl)
    def handle_data(self, d):
        if self.in_gh: self.gh += d
    def handle_endtag(self, t):
        if t in VOID: return
        if t == 'li' and self.in_gh: self.cur_group = self.gh.strip(); self.in_gh = False
        if not self.stack or self.stack[-1] != t: self.err.append((t, self.stack[-3:]))
        else: self.stack.pop(); self.cls.pop()


p = P(); p.feed(s)
lang = re.search(r'<html lang="(\w+)"', s).group(1)
mode = 'tailored CV' if a.tailored else 'master CV'
print(f'{a.html} ({mode}, lang={lang})')
if p.err or p.stack: flag(f'HTML not balanced: {p.err[:3]} {p.stack}')
css = re.search(r'<style>(.*?)</style>', s, re.S).group(1)
defined = set(re.findall(r'\.([a-zA-Z][\w-]*)', re.sub(r'\{[^}]*\}', '{}', css)))
# 'highlight' is a pattern class: used only in tailored CVs (master CV has no highlighted tags)
unused = sorted(c for c in defined if c not in p.classes and c not in {'page', 'body', 'sidebar', 'main', 'highlight'})
if unused: flag(f'CSS classes unused in HTML: {unused}')
if a.tailored and 'skill-tag' in p.classes and p.classes['highlight'] == 0:
    flag('tailored CV without any highlighted tag (class "skill-tag highlight" for literal requirements of the offer)')
if not a.tailored and p.classes['highlight']:
    flag('master CV with highlighted tags (highlight exists only in CV tailored to an offer)')
title = re.search(r'<title>(.*?)</title>', s).group(1)
print('title:', title)

body = re.sub(r'<style>.*?</style>', '', s, flags=re.S)
body = re.sub(r'<div class="print-hint.*?</div>\n\n', '', body, flags=re.S)
footer_m = re.search(r'<div class="footer">(.*?)\n  </div>', s, re.S)
footer = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', footer_m.group(1))).strip() if footer_m else ''
txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', body)).replace(footer, '')
x = re.findall(r'[\U0001F300-\U0001FAFF☀-➿←-⇿]', txt)
if x: flag(f'emoji/arrows in content: {x}')
if lang == 'en':
    x = re.findall(r'\b(I|me|my|we|our)\b', txt)
    if x: flag(f'personal pronouns: {x}')
    x = re.findall(r'</span> (To \w+)', s)
    if x: flag(f'bullets starting with "To ": {x}')
if lang == 'pl':
    x = re.findall(r'\b\w+(?:ano|ono)\b', txt)
    if x: flag(f'PL impersonal -ano/-ono: {x}')
x = re.findall(r'\[[A-ZŁŚŻ][^\]]{3,}\]|Lorem|Placeholder', txt)
if x: flag(f'placeholders: {x}')
x = re.findall(r'.{25}—.{15}', re.sub(r'<div class="ka-line">.*?</div>', '', body, flags=re.S))
if x: flag(f'long dashes outside Key Achievements: {x}')

m = re.search(r'<div class="summary">\s*(.*?)\s*</div>', s, re.S)
if m:
    summ = html.unescape(m.group(1))
    nums = [n for n in re.findall(r'\d[\d,.+]*', summ) if not re.fullmatch(r'\d{2}\.\d{4}|\d{4}|\d{1,2}\+?', n)]
    if nums: flag(f'summary numbers other than years/dates (metrics belong in Key Achievements): {nums}')
    if '—' in summ: flag('long dash in summary')
    n_sent = len(re.findall(r'[.!?] (?=[A-ZŁŚŻ])', summ)) + 1
    print(f'summary sentences (approx.): {n_sent}')
    if a.tailored and not 3 <= n_sent <= 5:
        flag(f'tailored CV: summary has {n_sent} sentences (3-5); also measure that it fits in max 5 lines')
pills = re.findall(r'comp-pill-label">(.*?)</span>\s*<span class="comp-pill-sub">(.*?)</span>', s, re.S)
if len(pills) != 5: flag(f'pills: {len(pills)} (should be 5)')
x = [q[0] for q in pills if re.search(r'\d', q[0] + q[1])]
if x: flag(f'pills with digits: {x}')
x = [(q[0], len(q[1].split('·'))) for q in pills if not 2 <= len(q[1].split('·')) <= 3]
if x: flag(f'pill sub-labels should have 2-3 phrases: {x}')
n_ka = len(re.findall(r'class="ka-line"', s))
print('Key Achievements lines:', n_ka)
if a.tailored and not 3 <= n_ka <= 5: flag(f'tailored CV: Key Achievements has {n_ka} lines (3-5)')
x = re.findall(r'<span class="kw">([^<]*[^:<])</span>', s)
if x: flag(f'.kw without colon: {x}')

tags = re.findall(r'<span class="skill-tag[^"]*">(.*?)</span>', s)
hl = len(re.findall(r'skill-tag highlight', s))
print(f'tags: {len(tags)} | highlighted: {hl}')
x = [t for t, c in collections.Counter(tags).items() if c > 1]
if x: flag(f'duplicate tags: {x}')
print('group labels:', re.findall(r'skill-group-label">(.*?)</div>', s))

def norm(t): return re.sub(r'\s*/\s*', '/', re.sub(r'\(.*?\)', '', html.unescape(t))).strip().lower()

tm = re.search(r'(?:Technologies|Technologie)[^<]*:</span>(.*?)</li>', s)
if tm:
    items = [x.strip(' .') for x in re.split(r',\s*(?![^()]*\))', tm.group(1))]
    tl = [norm(t) for t in tags]
    for it in items:
        base = norm(it)
        if not (any(base == t or base in t or t in base for t in tl) or any(base.rstrip('s') in t for t in tl)):
            flag(f'Technologies item without a matching tag (check manually): {it}')
x = re.findall(r'letter-spacing:\s*([\d.]+)px', css)
if any(float(v) > 1 for v in x): flag(f'letter-spacing above 1px: {x} (section headings must be <= 1)')

# ---- problem -> solution mechanism (.prob) ----
pm = list(re.finditer(r'(.{0,12})<em class="prob">(.*?)</em>(.)', s, re.S))
print(f'.prob: {len(pm)}')
FIN = (r'\b(was|were|is|are|had|has|have|did)\b' if lang == 'en'
       else r'\b(był[aoy]?|były|jest|są|zrezygnował[a]?|został[aoy]?)\b')
for mm in pm:
    before, ph, after = mm.groups()
    ph = html.unescape(ph); lab = ph[:50]
    if after != ';': flag(f'.prob: no semicolon right after </em> -> {lab}')
    if not (before.endswith('</span> ') or before.endswith('</strong> ')): flag(f'.prob: not right after .kw label or <strong> role -> {lab}')
    if ph[:1] != ph[:1].upper(): flag(f'.prob: should start with a capital letter -> {lab}')
    if re.search(r'\d', ph): flag(f'.prob: digits (metrics stay in the solution) -> {lab}')
    if re.search(r'[:.;]', ph): flag(f'.prob: colon/period/semicolon inside the phrase -> {lab}')
    if re.search(FIN, ph, re.I): flag(f'.prob: possible finite verb (phrase must be nominal) -> {lab}')
    if len(ph.split()) < 2: flag(f'.prob: 1 word, check that it names the problem -> {lab}')
FORBID = {'summary', 'comp-pill', 'sidebar', 'footer'}
for ctx, grp in p.probs:
    if ctx & FORBID: flag(f'.prob inside forbidden zone (summary / Key Achievements / pills / sidebar / footer): {sorted(ctx & FORBID)}')
    if 'job' not in ctx and not (ctx & FORBID): flag('.prob outside an experience entry')
    if a.tailored and not ('job-main' in ctx and grp and re.search(r'Main Achievements|Główne osiągnięcia', grp, re.I)):
        flag(f'tailored CV: .prob only in "Main Achievements and Projects" blocks of main jobs (group: {grp})')
if re.search(r'<li><span class="kw">Technolog[^<]*</span>[^<]*<em class="prob"', s):
    flag('.prob in the Technologies line')

# ---- parity with the other-language file ----
if a.parity:
    s2 = open(a.parity, encoding='utf-8').read(); p2 = P(); p2.feed(s2)
    keys = ['skill-tag', 'skill-group', 'skill-group-label', 'section', 'section-title', 'kw', 'metric', 'comp-pill',
            'ka-line', 'job', 'job-main', 'divider', 'edu-item', 'group-head', 'prob']
    print(f'parity {a.html} vs {a.parity}:')
    n0 = N
    for k in keys + ['li']:
        c1 = len(re.findall(r'<li', s)) if k == 'li' else p.classes[k]
        c2 = len(re.findall(r'<li', s2)) if k == 'li' else p2.classes[k]
        if c1 != c2: flag(f'parity: {k} = {c1} vs {c2}')
    if N == n0: print('  parity OK')

if a.pdf:
    t = subprocess.run(['pdftotext', '-raw', a.pdf, '-'], capture_output=True, text=True).stdout
    x = set(re.findall(r'[^\x00-\x7F -ɏ–—·•▸€’“”\n\f]', t))
    if x: flag(f'odd characters in PDF text: {x}')

print(f'FINDINGS: {N}')
sys.exit(1 if N else 0)
