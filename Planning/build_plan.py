#!/usr/bin/env python3
"""Build and check the Assignment 8 sources and PDF. Requires reportlab and pypdf."""
import json
from datetime import date
from html import escape
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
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


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join(['---'] * len(headers)) + ' |'] +
                     ['| ' + ' | '.join(str(c).replace('\n', '<br>') for c in row) + ' |' for row in rows])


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
                    table(['ID', 'Date', 'Outcome and status', 'Demonstration and check', 'Verifier', 'Dependencies'],
                          [[m['id'], m['date'], m['name'] + ' - ' + m['status'], m['check'], m['verifier'], ', '.join(m['dependencies']) or '-'] for m in MILESTONES]))
    sections.append('## 3. Table 1: Timeline (Assignment #6)\n\n' + '\n\n'.join(DATA['schedule_notes']) + '\n\n' +
                    table(['Task', 'Statement', 'Owner', 'Start', 'Base finish', '20% reserve window', 'Completion', 'Dependencies', 'Base + reserve'], timeline_rows()) +
                    '\n\n### Milestone rows\n\n' + table(['ID', 'Milestone', 'Completion', 'Dependencies'],
                    [[m['id'], m['name'], m['date'], ', '.join(m['dependencies']) or '-'] for m in MILESTONES]) +
                    '\n\n### Protected blocks and calendar limits\n\n' +
                    table(['ID', 'Start', 'End', 'Type', 'Purpose and linked risk'], [[b['id'], b['start'], b['end'], b['kind'], b['purpose']] for b in BLOCKS]) +
                    '\n\n### Critical path\n\n' + DATA['critical_path'])
    sections.append('## 4. Table 2: Effort Matrix (Assignment #6)\n\n' + '\n\n'.join(DATA['effort_notes']) + '\n\n' +
                    table(['Task', 'Statement'] + MEMBERS + ['Total hours'], effort_rows()) +
                    '\n\n### Estimate inputs\n\nO = optimistic; M = most likely; P = pessimistic. Each value gives total team hours.\n\n' +
                    table(['Task', 'O', 'M', 'P', 'Expected hours', '20% reserve', 'Planned hours'],
                    [[t['id'], *t['estimate'], f'{expected(t):g}', f'{expected(t)*.2:g}', f'{expected(t)*1.2:g}'] for t in TASKS]) +
                    '\n\n### Workload control\n\n' + '\n\n'.join(DATA['workload']))
    sections.append('## 5. Work breakdown structure\n\n' + '\n\n'.join(
                    f"### {p['id']}. {p['name']}\n\n" + '\n'.join(
                    f"- {i}. {statement(next(t for t in TASKS if t['id'] == i))}" for i in p['tasks']) for p in DATA['phases']))
    sections.append('## 6. Risk register\n\n' + DATA['risk_note'] + '\n\n' +
                    table(['ID / category', 'Risk', 'Likelihood / impact', 'Strategy', 'Mitigation', 'Owner', 'Trigger', 'Timeline response'],
                    [[r['id'] + ' / ' + r['category'], r['risk'], r['likelihood'] + ' / ' + r['impact'], r['strategy'], r['mitigation'], r['owner'], r['trigger'], r['response']] for r in DATA['risks']]))
    return '\n\n'.join(sections) + '\n'


INK = colors.HexColor('#152D40')
TEAL = colors.HexColor('#087E8B')
PALE = colors.HexColor('#EDF4F6')
STYLES = {
    'title': ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=26, leading=30, textColor=INK, spaceAfter=14),
    'h1': ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=18, leading=22, textColor=INK, spaceAfter=12),
    'h2': ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=12, leading=15, textColor=TEAL, spaceBefore=9, spaceAfter=7),
    'body': ParagraphStyle('body', fontName='Helvetica', fontSize=10.5, leading=14.5, textColor=INK, spaceAfter=8),
    'small': ParagraphStyle('small', fontName='Helvetica', fontSize=8.8, leading=12, textColor=INK, spaceAfter=6),
    'cell': ParagraphStyle('cell', fontName='Helvetica', fontSize=8, leading=10.7, textColor=INK),
    'head': ParagraphStyle('head', fontName='Helvetica-Bold', fontSize=8, leading=10.5, textColor=colors.white),
}


def para(s, style='body'):
    return Paragraph(escape(str(s)).replace('\n', '<br/>'), STYLES[style])


def pdf_table(headers, rows, widths):
    data = [[para(c, 'head') for c in headers]] + [[para(c, 'cell') for c in row] for row in rows]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), INK), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, PALE]),
        ('LEFTPADDING', (0, 0), (-1, -1), 7), ('RIGHTPADDING', (0, 0), (-1, -1), 7),
        ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LINEBELOW', (0, 0), (-1, 0), .6, TEAL),
    ]))
    return t


def render_pdf():
    story = []
    def heading(s): story.append(para(s, 'h1'))
    def body(s): story.append(para(s))
    def newpage(s): story.append(PageBreak()); heading(s)
    story.append(para('PULSE', 'title'))
    heading('Assignment 8')
    body('Task List, Milestones, Timeline, and Effort Matrix')
    story.append(Spacer(1, 12))
    body('Team: ' + ', '.join(MEMBERS) + '.')
    body('Advisor: Jeffrey Gundler')
    body('Plan date: October 27, 2026')
    body('Due: October 28, 2026, 11:59 p.m. | America/New_York')
    for s in DATA['basis']: body(s)
    story.append(Spacer(1, 8))
    story.append(pdf_table(['Tasks', 'Primary tasks per member', 'Task hours', 'Hours per member'], [['21', '7', '594', '198']], [130]*4))
    body('Contents: 1. Task List; 2. Milestones List; 3. Table 1, Timeline; 4. Table 2, Effort Matrix; 5. Work breakdown structure; 6. Risk register.')
    newpage('1. Task List (Assignment #5)')
    body('C1-C6 retain the exact D0-D2 module names. Each task has one primary owner.')
    for t in TASKS:
        story.append(para(f"{t['id']}. {statement(t)}", 'body'))
    newpage('2. Milestones List (Assignment #6)')
    body(DATA['milestone_note'])
    for label, subset in [('Completed course work', [m for m in MILESTONES if m['status'].startswith('Complete')]),
                          ('Remaining course work and fall gates', [m for m in MILESTONES if not m['status'].startswith('Complete') and m['date'] < '2027']),
                          ('Implementation semester gates', [m for m in MILESTONES if m['date'] >= '2027'])]:
        if label != 'Completed course work': newpage('2. Milestones List | continued')
        story.append(para(label, 'h2'))
        for m in subset:
            story.append(KeepTogether([para(f"{m['id']} | {m['date']} | {m['name']}", 'h2'),
                 para('Status: ' + m['status'] + '. ' + m['check']),
                 para('Verifier: ' + m['verifier'] + '. Dependencies: ' + (', '.join(m['dependencies']) or 'none') + '.', 'small')]))
    newpage('3. Table 1: Timeline (Assignment #6)')
    for s in DATA['schedule_notes']: story.append(para(s, 'small'))
    for label, subset in [('Fall work', TASKS[:9]), ('Board work', TASKS[9:18]), ('Acceptance and release', TASKS[18:])]:
        if label != 'Fall work': newpage('3. Table 1 | ' + label)
        story.append(para(label, 'h2'))
        rows = [[t['id'] + (' *' if t['critical'] else '') + '\n' + t['owner'], t['statement'],
                 t['start'] + '\nBase: ' + t['base_end'], t['buffer_start'] + '\nto ' + t['end'],
                 t['end'] + '\n' + ', '.join(t['dependencies']), f'{expected(t):g} + {expected(t)*.2:g} h'] for t in subset]
        story.append(pdf_table(['Task / owner', 'Statement', 'Start / base finish', '20% reserve', 'Completion / deps', 'Base + reserve'], rows, [82, 157, 76, 73, 78, 54]))
        if label == 'Acceptance and release':
            story.append(para('Critical path', 'h2')); body(DATA['critical_path'])
    newpage('3. Table 1 | Milestone rows')
    story.append(pdf_table(['ID', 'Milestone', 'Completion', 'Dependencies'],
                [[m['id'], m['name'], m['date'], ', '.join(m['dependencies']) or '-'] for m in MILESTONES], [40, 260, 85, 135]))
    newpage('3. Table 1 | Protected blocks')
    body('The team uses these blocks for checks and repairs. The team adds no new feature work during a protected block.')
    story.append(pdf_table(['ID / type', 'Start', 'End', 'Purpose and linked risk'],
                 [[b['id'] + '\n' + b['kind'], b['start'], b['end'], b['purpose']] for b in BLOCKS], [73, 76, 76, 295]))
    newpage('4. Table 2: Effort Matrix (Assignment #6)')
    for s in DATA['effort_notes']: body(s)
    story.append(pdf_table(['Task', 'Statement', 'Jacob Cohen', 'Sujal Choukse', 'Yatharth Bajaj', 'Total h'], effort_rows(), [42, 230, 62, 62, 68, 56]))
    story.append(para('Workload control', 'h2'))
    for s in DATA['workload']: story.append(para(s, 'small'))
    newpage('4. Table 2 | Estimates and workload')
    body('O = optimistic; M = most likely; P = pessimistic. Each estimate gives total team hours, before the 20% reserve.')
    story.append(pdf_table(['Task', 'O', 'M', 'P', 'Expected h', 'Reserve h', 'Planned h'],
                 [[t['id'], *t['estimate'], f'{expected(t):g}', f'{expected(t)*.2:g}', f'{expected(t)*1.2:g}'] for t in TASKS], [48, 50, 50, 50, 110, 106, 106]))
    newpage('5. Work breakdown structure')
    for phase in DATA['phases']:
        story.append(para(phase['id'] + '. ' + phase['name'], 'h2'))
        for i in phase['tasks']:
            t = next(t for t in TASKS if t['id'] == i)
            story.append(para(i + '. ' + statement(t), 'small'))
    newpage('6. Risk register')
    body(DATA['risk_note'])
    for i, r in enumerate(DATA['risks']):
        story.append(KeepTogether([para(r['id'] + ' | ' + r['category'] + ' | ' + r['risk'], 'h2'),
            para('Likelihood: ' + r['likelihood'] + '. Impact: ' + r['impact'] + '. Strategy: ' + r['strategy'] + '.', 'small'),
            para('Mitigation: ' + r['mitigation'], 'small'),
            para('Owner: ' + r['owner'] + '. Trigger: ' + r['trigger'], 'small'),
            para('Timeline response: ' + r['response'], 'small')]))
    path = OUT / 'Assignment_8_Plan.pdf'
    def footer(c, doc):
        c.setFillColor(INK); c.setFont('Helvetica', 8)
        c.drawString(46, 29, 'Pulse | Assignment 8 | 2026-10-27')
        c.drawRightString(566, 29, str(doc.page))
    doc = SimpleDocTemplate(str(path), pagesize=(612, 792), leftMargin=46, rightMargin=46,
                            topMargin=42, bottomMargin=47, title='Pulse - Assignment 8',
                            author=', '.join(MEMBERS), subject='Task List, Milestones, Timeline, and Effort Matrix')
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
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
