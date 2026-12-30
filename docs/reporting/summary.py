"""Insert or verify the sporting summary in one or more Italy walkthroughs."""
import argparse
import csv
import json
from html import escape
from pathlib import Path

START = '<!-- sporting-summary -->'
END = '<!-- end-sporting-summary -->'


def render(folder, web):
    meta = json.loads((folder / 'sport.json').read_text())
    with (folder / 'results.csv').open() as f:
        games = list(csv.DictReader(f))
    if set(meta['seasons']) != {g['year'] for g in games}:
        raise ValueError(f'{folder} needs an outcome for each season')
    def emphasis(s):
        return f'<strong>{escape(s)}</strong>' if web else f'**{s}**'
    def paragraph(s):
        return f'<p>{s}</p>' if web else s
    def match(g):
        score = f"{g['opponent']} {g['gf']}–{g['ga']}"
        if g.get('shootout'):
            score += ' (' + g['shootout'].replace('-', '–') + ' on penalties)'
        num = g['game'].zfill(2)
        return f'<a href="#g{num}">{escape(score)}</a>' if web else f'[{score}]({num}.md)'
    def record(rows):
        return '–'.join(str(sum(g['outcome'] == t for g in rows)) for t in 'WDL')
    out = [START, '<section id="sport"><h2>Sporting summary</h2>' if web else '## Sporting summary',
           paragraph(emphasis(meta['headline']))]
    for year, season in meta['seasons'].items():
        rows = [g for g in games if g['year'] == year]
        q = [g for g in rows if g['competition'] == 'qualifying']
        fr = [g for g in rows if g['competition'] == 'friendly']
        group = [g for g in rows if g['competition'] == 'group stage']
        ko = [g for g in rows if g['competition'] not in ('qualifying', 'friendly', 'group stage')]
        pts = sum({'W': 2, 'D': 1, 'L': 0}[g['outcome']] for g in q)
        title = year + ' ' + season['competition']
        out.append(f'<h3>{escape(title)}</h3>' if web else '### ' + title)
        out.append(paragraph(emphasis('Qualifying') + f" · {season['place']} with {pts} points ({record(q)}). " + season['result']))
        if group:
            out.append(paragraph(emphasis('Finals group') + ' · ' + season['group'] + ' ' + ', '.join(map(match, group)) + '.'))
        if ko:
            labels = {'last 16':'Round of 16', 'qtr-final':'Quarter-final', 'semi-final':'Semi-final', '3rd place':'Third-place match', 'final':'Final'}
            out.append(paragraph(emphasis('Knockouts') + ' · ' + '. '.join(labels[g['competition']] + ' against ' + match(g) for g in ko) + '.'))
        if season.get('note'):
            out.append(paragraph(season['note']))
        out.append(paragraph(emphasis('Friendlies') + f' · {record(fr)} in {len(fr)} games.'))
    out.append(paragraph('Records show wins–draws–losses. Scores list Italy first. A win earns two points.'))
    if web:
        out.append('</section>')
    out.append(END)
    return '\n\n'.join(out)


def update(folder, check):
    for name in ['README.md', 'Italy.html']:
        web = name.endswith('html')
        path = folder / name
        text = path.read_text()
        summary = render(folder, web)
        if web:
            pos = text.index('<main>') + len('<main>')
        else:
            pos = text.index('\n\n') + 2
        tail = text[pos:]
        if tail.startswith(START):
            tail = tail[tail.index(END) + len(END):].lstrip('\n')
        result = text[:pos] + summary + '\n\n' + tail
        if result != text:
            if check:
                raise SystemExit(f'Summary missing or outdated in {path}')
            path.write_text(result)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders', type=Path, nargs='+')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for folder in args.folders:
        update(folder, args.check)
