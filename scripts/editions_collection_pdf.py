#!/usr/bin/env python3
"""Sommaire officiel du niveau 1 : liste des dix matchs et empreintes des vingt PDF. Ne certifie rien."""
import hashlib, json
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
for n, f in [('Body', 'DejaVuSans.ttf'), ('Strong', 'DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(n, '/usr/share/fonts/truetype/dejavu/' + f))
NAVY = colors.HexColor('#15354A'); GRAY = colors.HexColor('#51616B')
T = ParagraphStyle('t', fontName='Strong', fontSize=22, leading=28, textColor=NAVY, spaceAfter=10)
S = ParagraphStyle('s', fontName='Body', fontSize=10, leading=15, textColor=GRAY, spaceAfter=10)
C = ParagraphStyle('c', fontName='Body', fontSize=8, leading=11)
CB = ParagraphStyle('cb', fontName='Strong', fontSize=8, leading=11, textColor=colors.white)
rows = [[Paragraph(h, CB) for h in ('Match', 'Lecteur (pages)', 'Arbitrage (pages)', 'Noms propres', 'Empreinte lecteur', 'Empreinte arbitrage')]]
for m in range(1, 11):
    reg = json.loads((ROOT / f'registre/certification/match-{m:02d}.json').read_text())
    pdf = json.loads((ROOT / f'audit/certification/pdf-match-{m:02d}.json').read_text())
    assert all(q['final_status'] == 'VALIDE_FINAL' for q in reg['questions'])
    l, a = pdf['files']
    assert hashlib.sha256((ROOT / l['file']).read_bytes()).hexdigest() == l['sha256']
    np_ = sum(q['response_type'] == 'nom_propre' for q in reg['questions'])
    rows.append([Paragraph(f'{m:02d}', C), Paragraph(str(l['pages']), C), Paragraph(str(a['pages']), C), Paragraph(f'{np_}/96', C),
                 Paragraph(l['sha256'][:16], C), Paragraph(a['sha256'][:16], C)])
tab = Table(rows, colWidths=[40, 70, 80, 70, 120, 120], repeatRows=1)
tab.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), NAVY), ('GRID', (0, 0), (-1, -1), 0.3, colors.HexColor('#DCE4E8')),
                         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
story = [Paragraph('PONDEURMATCH', T), Paragraph('NIVEAU 1 · SOMMAIRE DE LA COLLECTION', ParagraphStyle('h', fontName='Strong', fontSize=12, leading=17, textColor=NAVY, spaceAfter=8)),
         Paragraph('Édition officielle · 10 matchs · 960 questions · 20 rubriques par match · vingt PDF (lecteur et arbitrage) · empreintes SHA-256 abrégées (valeurs complètes dans audit/certification/pdf-match-NN.json). '
                   'Ce sommaire ne remplace pas la décision de certification de l\'étape 10.', S), Spacer(1, 6), tab]
OUT = ROOT / 'output/pdf/niveau-1-sommaire.pdf'
SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=43, rightMargin=43, topMargin=47, bottomMargin=53,
                  title='PONDEURMATCH Niveau 1 - Sommaire', author='PONDEURMATCH').build(story)
d = dict(file='output/pdf/niveau-1-sommaire.pdf', sha256=hashlib.sha256(OUT.read_bytes()).hexdigest(), reviewed_at='2026-12-20')
(ROOT / 'audit/certification/pdf-collection.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print(OUT.relative_to(ROOT))
