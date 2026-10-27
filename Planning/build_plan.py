#!/usr/bin/env python3
"""Build the plan with Pandoc default styles. Requires pandoc, pdflatex, and pypdf."""
import json
from datetime import date
from pathlib import Path

import subprocess
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'Planning'
OUT = ROOT / 'documents/sd1/assignments/assignment-8'
DATA = json.loads((HERE / 'plan.json').read_text())
MEMBERS = DATA['members']
TASKS = DATA['tasks']
MILESTONES = DATA['milestones']
BLOCKS = DATA['blocks']


def expected(t):
    o, m, p = t['estimate']
    return (o + 4 * m + p) / 6


def statement(t):
    return f"{t['statement']} Owner: {t['owner']}."


def tasklist():
    return '\n\n'.join(f"{t['id']}. {statement(t)}" for t in TASKS)


def table(headers, rows, widths=None):
    separators = ['-' * n for n in widths] if widths else ['---'] * len(headers)
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join(separators) + ' |'] +
                     ['| ' + ' | '.join(str(c).replace('\n', ' ') for c in row) + ' |' for row in rows])


def timeline_rows():
    rows = []
    for t in TASKS:
        rows.append([t['id'] + (' *' if t['critical'] else ''), t['statement'], t['owner'], t['start'],
                     t['base_end'], f"{t['buffer_start']} to {t['end']}", t['end'], ', '.join(t['dependencies']) or 'A8',
                     f"{expected(t):g} + {expected(t)*.2:g} h"])
    return rows


def effort_rows():
    rows = []
    for t in TASKS:
        rows.append([t['id'], t['statement']] +
                    [f"{t['hours'][m]:g}" + (' P' if t['owner'] == m else '') for m in MEMBERS] +
                    [f"{sum(t['hours'].values()):g}"])
    rows.append(['TOTAL', 'All task hours, including the task reserve'] +
                [f"{sum(t['hours'][m] for t in TASKS):g}" for m in MEMBERS] +
                [f"{sum(sum(t['hours'].values()) for t in TASKS):g}"])
    return rows


def validate():
    ids = [t['id'] for t in TASKS]
    assert ids == [f'T{i}' for i in range(1, len(TASKS)+1)]
    assert 10 <= len(TASKS) <= 25
    known = set(ids) | {m['id'] for m in MILESTONES} | {b['id'] for b in BLOCKS}
    for t in TASKS:
        assert t['owner'] in MEMBERS
        assert t['statement'].split()[0] in {'Specify', 'Research', 'Investigate', 'Design', 'Develop', 'Obtain', 'Document', 'Test', 'Validate', 'Refine'}
        assert any(c in t['statement'] for c in ['C1 Sensor Driver', 'C2 Edge', 'C3 Node', 'C4 Transport Adapter', 'C5 Hub', 'C6 Builder'])
        assert set(t['hours']) == set(MEMBERS)
        assert t['hours'][t['owner']] > max(t['hours'][m] for m in MEMBERS if m != t['owner'])
        assert abs(sum(t['hours'].values()) - expected(t)*1.2) < 1e-8
        assert t['start'] <= t['base_end'] < t['buffer_start'] <= t['end']
        assert (date.fromisoformat(t['end']) - date.fromisoformat(t['start'])).days <= 13
        for dep in t['dependencies']:
            assert dep in known
            if dep.startswith('T'):
                assert next(x for x in TASKS if x['id'] == dep)['end'] < t['start'], (t['id'], dep)
            elif dep in {m['id'] for m in MILESTONES}:
                assert next(m for m in MILESTONES if m['id'] == dep)['date'] < t['start'], (t['id'], dep)
        for b in BLOCKS:
            if b['kind'] == 'protected' or (b['kind'] == 'no work' and b['start'] != b['end']):
                assert t['end'] < b['start'] or t['start'] > b['end'], (t['id'], b['id'])
    for m in MILESTONES:
        for dep in m['dependencies']:
            assert dep in known
            if dep.startswith('T'):
                assert next(x for x in TASKS if x['id'] == dep)['end'] <= m['date']
            elif dep in {b['id'] for b in BLOCKS}:
                assert next(b for b in BLOCKS if b['id'] == dep)['end'] <= m['date']
    assert sum(len(p['tasks']) for p in DATA['phases']) == len(TASKS)
    assert sorted(x for p in DATA['phases'] for x in p['tasks']) == sorted(ids)
    # The task reserve and the protected milestone blocks must stay separate.
    assert all(t['buffer_start'] > t['base_end'] for t in TASKS)
    assert all(sum(t['owner'] == m for t in TASKS) == 7 for m in MEMBERS)
    assert all(sum(t['hours'][m] for t in TASKS) == 198 for m in MEMBERS)
    return True


def markdown():
    sections = []
    sections.append('# Pulse | Assignment 8\n\nTask List, Milestones, Timeline, and Effort Matrix\n\n'
                    '**Team:** ' + ', '.join(MEMBERS) + '.\n\n**Advisor:** Jeffrey Gundler.\n\n'
                    '**Plan date:** 2026-10-27. **Assignment deadline:** 2026-10-28, 11:59 p.m., America/New_York.\n\n' +
                    '\n\n'.join(DATA['basis']))
    sections.append('## 1. Task List (Assignment #5)\n\n' + tasklist())
    sections.append('## 2. Milestones List (Assignment #6)\n\n' + DATA['milestone_note'] + '\n\n' +
                    '\n\n'.join(f"### {m['id']} | {m['date']} | {m['name']}\n\n"
                    f"**Status:** {m['status']}.\n\n{m['check']}\n\n"
                    f"**Verifier:** {m['verifier']}. **Dependencies:** {', '.join(m['dependencies']) or 'none'}."
                    for m in MILESTONES))
    sections.append('## 3. Table 1: Timeline (Assignment #6)\n\n' + '\n\n'.join(DATA['schedule_notes']) + '\n\n' +
                    table(['Task and statement', 'Owner', 'Start', 'Finish', 'Depends'],
                    [[t['id'] + (' *' if t['critical'] else '') + '. ' + t['statement'], t['owner'], t['start'], t['end'],
                      ', '.join(t['dependencies']) or 'A8'] for t in TASKS], [40, 16, 16, 16, 12]) +
                    '\n\n### Table 1: Task reserve details\n\n' +
                    table(['Task', 'Base finish', '20% reserve window', 'Base + reserve'],
                    [[t['id'], t['base_end'], t['buffer_start'] + ' to ' + t['end'],
                    f"{expected(t):g} + {expected(t)*.2:g} h"] for t in TASKS], [10, 22, 48, 20]) +
                    '\n\n### Table 1: Milestone rows\n\n' + table(['ID', 'Milestone', 'Completion', 'Depends'],
                    [[m['id'], m['name'], m['date'], ', '.join(m['dependencies']) or '-'] for m in MILESTONES], [10, 50, 20, 20]) +
                    '\n\n### Table 1: Protected blocks and calendar limits\n\n' +
                    table(['ID', 'Dates and purpose'], [[b['id'], b['start'] + ' to ' + b['end'] + '. ' + b['kind'] + '. ' + b['purpose']] for b in BLOCKS], [10, 90]) +
                    '\n\n### Critical path\n\n' + DATA['critical_path'])
    sections.append('## 4. Table 2: Effort Matrix (Assignment #6)\n\n' + '\n\n'.join(DATA['effort_notes']) + '\n\n' +
                    'Task IDs refer to the exact statements in the Task List and Table 1.\n\n' +
                    table(['Task'] + MEMBERS + ['Total h'],
                    [[r[0]] + r[2:] for r in effort_rows()], [12, 23, 23, 24, 18]) +
                    '\n\n### Estimate inputs\n\nO = optimistic; M = most likely; P = pessimistic. Each value gives total team hours.\n\n' +
                    table(['Task', 'O', 'M', 'P', 'Expected h', 'Reserve h', 'Planned h'],
                    [[t['id'], *t['estimate'], f'{expected(t):g}', f'{expected(t)*.2:g}', f'{expected(t)*1.2:g}'] for t in TASKS], [12, 9, 9, 9, 21, 20, 20]) +
                    '\n\n### Workload control\n\n' + '\n\n'.join(DATA['workload']))
    sections.append('## 5. Work breakdown structure\n\n' + '\n\n'.join(
                    f"### {p['id']}. {p['name']}\n\n" + '\n'.join(
                    f"- {i}. {statement(next(t for t in TASKS if t['id'] == i))}" for i in p['tasks']) for p in DATA['phases']))
    sections.append('## 6. Risk register\n\n' + DATA['risk_note'] + '\n\n' +
                    '\n\n'.join(f"### {r['id']} | {r['category']} | {r['risk']}\n\n"
                    f"**Likelihood:** {r['likelihood']}. **Impact:** {r['impact']}. **Strategy:** {r['strategy']}.\n\n"
                    f"**Mitigation:** {r['mitigation']}\n\n**Owner:** {r['owner']}.\n\n"
                    f"**Trigger:** {r['trigger']}\n\n**Timeline response:** {r['response']}" for r in DATA['risks']))
    return '\n\n'.join(sections) + '\n'


def render_pdf():
    path = OUT / 'Assignment_8_Plan.pdf'
    subprocess.run(['pandoc', str(HERE / 'Assignment_8_Plan.md'), '-o', str(path)], check=True)
    reader = PdfReader(path)
    text = '\n'.join(p.extract_text() for p in reader.pages)
    assert all(t['id'] in text for t in TASKS)
    assert '594' in text and '198' in text
    return path, len(reader.pages)


if __name__ == '__main__':
    validate()
    (ROOT / 'Tasklist.md').write_text('# Task List\n\n' + tasklist() + '\n')
    (HERE / 'Assignment_8_Plan.md').write_text(markdown())
    path, pages = render_pdf()
    print(f'PASS: 21 tasks; all owners, dependencies, dates, reserves, and totals agree. PDF: {pages} pages. {path}')
