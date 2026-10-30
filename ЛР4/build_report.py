# -*- coding: utf-8 -*-
"""Сборка отчёта: титульник из "Шаблон отчет.docx" + текст из .md, оформление — стилями Word.

Запуск (из папки СОС): python ЛР4/build_report.py ЛР4/Отчет_ЛР4.md ЛР4/Отчет_ЛР4.docx 4 "Модуль генерации отчетов"
Нужны: pip install python-docx pillow. Титульник берётся из СОС/Шаблон отчет.docx (путь ниже, TPL).
Рисунки в .md: ![Рис. N — подпись](путь/к/картинке.png), путь — относительно .md.

Всё оформление задаётся стилями, а не прямым форматированием абзацев:
  Body Text (Основной текст) — основной текст; «Обычный» не трогаем — на нём титульник
  Heading 1 / Heading 2   — заголовки (видны в области навигации, годятся для автооглавления)
  List Bullet / List Number — настоящие списки Word с нумерацией
  Caption (Название объекта) — подписи рисунков
  Рисунок, Код, Текст таблицы, Заголовок таблицы — служебные стили отчёта
  Strong, Код (знаки)     — выделение внутри строки
"""
import os
import re
import sys

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph
from PIL import Image

# Шаблон лежит в папке курса СОС — на уровень выше папки ЛР4 со сборщиком
TPL = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, 'Шаблон отчет.docx')
SRC, DST, LAB_NUM, LAB_NAME = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
BASE = os.path.dirname(os.path.abspath(SRC))
DISCIPLINE = 'Сервис ориентированные системы'
RUK = 'Мишанов Ф.'

BODY_FONT = 'Times New Roman'
CODE_FONT = 'Consolas'
TEXT_WIDTH_CM = 16.5                     # A4 минус поля шаблона: 21 - 3 - 1.5
MAX_PICTURE_CM = 20.5                    # предельная высота рисунка
SHORT_CODE_LINES = 25                    # блок кода не длиннее — не разрывается между страницами
BLACK = RGBColor(0, 0, 0)

BULLET_ABSTRACT, NUMBER_ABSTRACT = 90, 91


# ---------------------------------------------------------------- стили
def _fonts(font, name):
    font.name = name
    rpr = font.element.get_or_add_rPr()
    fonts = rpr.find(qn('w:rFonts'))
    if fonts is None:
        fonts = OxmlElement('w:rFonts')
        rpr.append(fonts)
    # Шрифты темы (asciiTheme и др.) в Word важнее явного имени шрифта — снимаем их.
    # Так было у стиля «Заголовок 2» в шаблоне кафедры: он оставался в Calibri Light.
    for attr in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        if fonts.get(qn(attr)) is not None:
            del fonts.attrib[qn(attr)]
    for attr in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        fonts.set(qn(attr), name)


def _style(doc, name, kind=WD_STYLE_TYPE.PARAGRAPH, base=None):
    try:
        st = doc.styles[name]
    except KeyError:
        st = doc.styles.add_style(name, kind)
    if base is not None:
        st.base_style = doc.styles[base]
    st.quick_style = True
    return st


def _outline(style, level):
    ppr = style.element.get_or_add_pPr()
    el = ppr.find(qn('w:outlineLvl'))
    if el is None:
        el = OxmlElement('w:outlineLvl')
        ppr.append(el)
    el.set(qn('w:val'), str(level))


def _shade(style, fill):
    ppr = style.element.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), fill)
    ppr.append(shd)


def define_styles(doc):
    # «Обычный» остаётся за титульником шаблона, текст отчёта — в «Основном тексте»
    normal = _style(doc, 'Body Text', base='Normal')
    _fonts(normal.font, BODY_FONT)
    normal.font.size = Pt(14)
    pf = normal.paragraph_format
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.first_line_indent = Cm(1.25)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for name, size, level in (('Heading 1', 16, 0), ('Heading 2', 14, 1)):
        st = _style(doc, name, base='Body Text')
        _fonts(st.font, BODY_FONT)
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = BLACK
        f = st.paragraph_format
        f.first_line_indent = Cm(0)
        f.alignment = WD_ALIGN_PARAGRAPH.LEFT
        f.space_before = Pt(12)
        f.space_after = Pt(6)
        f.keep_with_next = True
        _outline(st, level)
        st.next_paragraph_style = normal

    for name in ('List Bullet', 'List Number'):
        st = _style(doc, name, base='Body Text')
        f = st.paragraph_format
        f.first_line_indent = Cm(0)

    fig = _style(doc, 'Рисунок', base='Body Text')
    fig.paragraph_format.first_line_indent = Cm(0)
    fig.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fig.paragraph_format.keep_with_next = True
    fig.paragraph_format.space_before = Pt(6)

    cap = _style(doc, 'Caption', base='Body Text')
    _fonts(cap.font, BODY_FONT)
    cap.font.size = Pt(12)
    cap.font.bold = False
    cap.font.italic = False
    cap.font.color.rgb = BLACK
    cap.paragraph_format.first_line_indent = Cm(0)
    cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(6)

    code = _style(doc, 'Код', base='Body Text')
    _fonts(code.font, CODE_FONT)
    code.font.size = Pt(9)
    f = code.paragraph_format
    f.line_spacing = 1.0
    f.first_line_indent = Cm(0)
    f.left_indent = Cm(0.3)
    f.alignment = WD_ALIGN_PARAGRAPH.LEFT
    _shade(code, 'F2F2F2')

    cell = _style(doc, 'Текст таблицы', base='Body Text')
    cell.font.size = Pt(11)
    f = cell.paragraph_format
    f.line_spacing = 1.0
    f.first_line_indent = Cm(0)
    f.alignment = WD_ALIGN_PARAGRAPH.LEFT
    head = _style(doc, 'Заголовок таблицы', base='Текст таблицы')
    head.font.bold = True

    strong = _style(doc, 'Strong', WD_STYLE_TYPE.CHARACTER)
    strong.font.bold = True
    icode = _style(doc, 'Код (знаки)', WD_STYLE_TYPE.CHARACTER)
    _fonts(icode.font, CODE_FONT)
    icode.font.size = Pt(12)


# ---------------------------------------------------------------- списки Word
def _abstract(num_id, fmt, text):
    a = OxmlElement('w:abstractNum')
    a.set(qn('w:abstractNumId'), str(num_id))
    mlt = OxmlElement('w:multiLevelType')
    mlt.set(qn('w:val'), 'singleLevel')
    a.append(mlt)
    lvl = OxmlElement('w:lvl')
    lvl.set(qn('w:ilvl'), '0')
    for tag, val in (('w:start', '1'), ('w:numFmt', fmt), ('w:lvlText', text), ('w:lvlJc', 'left')):
        el = OxmlElement(tag)
        el.set(qn('w:val'), val)
        lvl.append(el)
    ppr = OxmlElement('w:pPr')
    ind = OxmlElement('w:ind')
    ind.set(qn('w:left'), str(int(1.25 * 567 + 0.75 * 567)))     # текст — 2 см от поля
    ind.set(qn('w:hanging'), str(int(0.75 * 567)))               # маркер — на 1,25 см
    ppr.append(ind)
    lvl.append(ppr)
    rpr = OxmlElement('w:rPr')
    fonts = OxmlElement('w:rFonts')
    for attr in ('w:ascii', 'w:hAnsi', 'w:cs'):
        fonts.set(qn(attr), BODY_FONT)
    rpr.append(fonts)
    lvl.append(rpr)
    a.append(lvl)
    return a


class Lists:
    """Описания нумерации: одно для маркеров, по одному экземпляру на каждый нумерованный список."""

    def __init__(self, doc):
        self.numbering = doc.part.numbering_part.element
        first_num = self.numbering.find(qn('w:num'))
        for a in (_abstract(BULLET_ABSTRACT, 'bullet', '–'), _abstract(NUMBER_ABSTRACT, 'decimal', '%1.')):
            if first_num is not None:
                first_num.addprevious(a)
            else:
                self.numbering.append(a)
        self.bullet_id = self._num(BULLET_ABSTRACT)

    def _num(self, abstract_id):
        num = self.numbering.add_num(abstract_id)
        return num.numId

    def new_numbered(self):
        num_id = self._num(NUMBER_ABSTRACT)
        num = [n for n in self.numbering.findall(qn('w:num')) if n.numId == num_id][0]
        override = OxmlElement('w:lvlOverride')
        override.set(qn('w:ilvl'), '0')
        start = OxmlElement('w:startOverride')
        start.set(qn('w:val'), '1')
        override.append(start)
        num.append(override)
        return num_id


def _set_num(paragraph, num_id):
    ppr = paragraph._p.get_or_add_pPr()
    numpr = OxmlElement('w:numPr')
    ilvl = OxmlElement('w:ilvl')
    ilvl.set(qn('w:val'), '0')
    nid = OxmlElement('w:numId')
    nid.set(qn('w:val'), str(num_id))
    numpr.append(ilvl)
    numpr.append(nid)
    ppr.append(numpr)


# ---------------------------------------------------------------- текст
def add_runs(par, text, doc):
    """**жирный** -> стиль Strong, `код` -> стиль «Код (знаки)»."""
    text = text.replace('\\_', '\u0001').replace('\\*', '\u0002')
    for part in re.split(r'(\*\*.+?\*\*|`[^`]+`)', text):
        if not part:
            continue
        if part.startswith('**') and part.endswith('**') and len(part) > 4:
            run = par.add_run(part[2:-2], style=doc.styles['Strong'])
        elif part.startswith('`') and part.endswith('`') and len(part) > 2:
            run = par.add_run(part[1:-1], style=doc.styles['Код (знаки)'])
        else:
            run = par.add_run(part)
        run.text = run.text.replace('\u0001', '_').replace('\u0002', '*')


# ---------------------------------------------------------------- таблицы
def _plain(s):
    return s.replace('**', '').replace('`', '')


def column_widths(rows, total=TEXT_WIDTH_CM):
    """Не уже самого длинного слова, остальное — пропорционально объёму текста."""
    n = len(rows[0])
    cells = [[_plain(r[j]) if j < len(r) else '' for r in rows] for j in range(n)]

    def word_cm(w, bold):
        cm = sum(0.27 if ch.isupper() else 0.14 if ch in '()[].,:;' else 0.21 for ch in w)
        return cm * (1.1 if bold else 1.0)

    min_w = [max(word_cm(w, i == 0) for i, c in enumerate(col) for w in (c.split() or [''])) + 0.5
             for col in cells]
    avg = [max(1.0, sum(len(c) for c in col[1:]) / max(1, len(col) - 1)) for col in cells]
    if sum(min_w) >= total:
        return [w * total / sum(min_w) for w in min_w]
    fixed, w = set(), [0.0] * n
    while True:
        rest = total - sum(min_w[j] for j in fixed)
        free = [j for j in range(n) if j not in fixed]
        s = sum(avg[j] for j in free)
        for j in free:
            w[j] = rest * avg[j] / s
        newly = [j for j in free if w[j] < min_w[j]]
        if not newly:
            return w
        for j in newly:
            fixed.add(j)
            w[j] = min_w[j]


def add_table(doc, rows):
    header = rows[0]
    t = doc.add_table(rows=len(rows), cols=len(header))
    t.style = doc.styles['Table Grid']
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate(rows):
        for j in range(len(header)):
            p = t.cell(i, j).paragraphs[0]
            p.style = doc.styles['Заголовок таблицы' if i == 0 else 'Текст таблицы']
            add_runs(p, row[j] if j < len(row) else '', doc)
    widths = column_widths(rows)
    tbl = t._tbl
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    tbl.tblPr.append(layout)
    for gc, wcm in zip(tbl.tblGrid.findall(qn('w:gridCol')), widths):
        gc.set(qn('w:w'), str(int(wcm * 567)))
    for ri, row in enumerate(t.rows):
        trpr = row._tr.get_or_add_trPr()
        trpr.append(OxmlElement('w:cantSplit'))
        if ri == 0:
            trpr.append(OxmlElement('w:tblHeader'))
        for cell, wcm in zip(row.cells, widths):
            cell.width = Cm(wcm)
    doc.add_paragraph()   # отступ после таблицы


# ---------------------------------------------------------------- титульник
def fill_title_page(doc):
    done = {'lab': False, 'disc': False, 'ruk': False}
    paras = doc.paragraphs
    i_ruk = next((i for i, p in enumerate(paras[:40]) if p.text.strip().startswith('Руководитель')), None)
    i_vyp = next((i for i, p in enumerate(paras[:40]) if p.text.strip().startswith('Выполнил')), None)
    for p in paras:
        if 'лабораторной работе №1' in p.text and LAB_NUM != '1':
            runs = p.runs
            for k, r in enumerate(runs):
                if '№1' in r.text:
                    r.text = r.text.replace('№1', '№' + LAB_NUM, 1)
                    break
                if k > 0 and runs[k - 1].text.endswith('№') and r.text.startswith('1'):
                    r.text = LAB_NUM + r.text[1:]
                    break
        if '…Название лабы…' in p.text:
            for r in p.runs:
                r.text = r.text.replace('…Название лабы…', LAB_NAME)
            done['lab'] = True
        if '…Название дисциплины…' in p.text:
            for r in p.runs:
                r.text = r.text.replace('…Название дисциплины…', DISCIPLINE)
            done['disc'] = True
    if i_ruk is not None and i_vyp is not None:
        for p in paras[i_ruk:i_vyp]:
            if '\u2026' in p.text:
                for r in p.runs:
                    r.text = r.text.replace('\u2026', RUK)
                done['ruk'] = True
                break
    return done


# ---------------------------------------------------------------- разбор markdown
def main():
    lines = open(SRC, encoding='utf-8').read().replace('\r\n', '\n').split('\n')
    doc = Document(TPL)
    done = fill_title_page(doc)
    define_styles(doc)
    # В шаблоне у строк шапки стоит уровень структуры 1 — из-за него они попадают в
    # навигацию и автооглавление. Снимаем уровень: внешний вид титульника не меняется.
    for tp in doc.paragraphs:
        ppr = tp._p.pPr
        if ppr is not None:
            for el in ppr.findall(qn('w:outlineLvl')):
                ppr.remove(el)
    lists = Lists(doc)
    n_title = len(doc.paragraphs)

    i = 0
    number_list = None            # текущий нумерованный список
    while i < len(lines):
        s = lines[i].strip()

        if s.startswith('<!--'):
            i += 1
            continue

        if s.startswith('```'):
            i += 1
            block = []
            while i < len(lines) and not lines[i].strip().startswith('```'):
                block.append(doc.add_paragraph(lines[i] or '', style=doc.styles['Код']))
                i += 1
            i += 1
            # Короткий блок кода целиком на одной странице и не отрывается от абзаца перед ним
            if block and len(block) <= SHORT_CODE_LINES:
                prev = block[0]._p.getprevious()
                if prev is not None and prev.tag == qn('w:p'):
                    Paragraph(prev, block[0]._parent).paragraph_format.keep_with_next = True
                for p in block[:-1]:
                    p.paragraph_format.keep_with_next = True
            number_list = None
            continue

        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:|-]+\|$', lines[i + 1].strip()):
            rows = [[c.strip() for c in s.strip('|').split('|')]]
            i += 2
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            add_table(doc, rows)
            number_list = None
            continue

        m = re.match(r'^!\[(.*)\]\((.+)\)$', s)
        if m:
            path = os.path.join(BASE, m.group(2))
            with Image.open(path) as im:
                ratio = im.height / im.width
            # во всю ширину текста, но не выше MAX_PICTURE_CM — место под подпись на той же странице
            width = min(TEXT_WIDTH_CM, MAX_PICTURE_CM / ratio)
            pic = doc.add_paragraph(style=doc.styles['Рисунок'])
            pic.add_run().add_picture(path, width=Cm(width))
            cap = doc.add_paragraph(style=doc.styles['Caption'])
            add_runs(cap, m.group(1), doc)
            i += 1
            number_list = None
            continue

        if s == '---' or not s:
            i += 1
            continue

        m = re.match(r'^(#{1,6})\s+(.*)$', s)
        if m:
            level = min(len(m.group(1)), 2)
            p = doc.add_paragraph(style=doc.styles['Heading %d' % level])
            add_runs(p, m.group(2), doc)
            # По ГОСТ приложение начинается с новой страницы
            if level == 1 and re.match(r'^(\d+\.\s*)?Приложение', m.group(2)):
                p.paragraph_format.page_break_before = True
            i += 1
            number_list = None
            continue

        m = re.match(r'^[-*]\s+(.*)$', s)
        if m:
            text = m.group(1)
            while i + 1 < len(lines) and lines[i + 1].startswith('  ') and lines[i + 1].strip() \
                    and not re.match(r'^([-*]|\d+\.)\s', lines[i + 1].strip()):
                text += ' ' + lines[i + 1].strip()
                i += 1
            p = doc.add_paragraph(style=doc.styles['List Bullet'])
            _set_num(p, lists.bullet_id)
            add_runs(p, text, doc)
            i += 1
            continue

        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m:
            text = m.group(2)
            while i + 1 < len(lines) and lines[i + 1].startswith('   ') and lines[i + 1].strip() \
                    and not re.match(r'^\d+\.\s', lines[i + 1].strip()):
                text += ' ' + lines[i + 1].strip()
                i += 1
            if number_list is None or m.group(1) == '1':
                number_list = lists.new_numbered()
            p = doc.add_paragraph(style=doc.styles['List Number'])
            _set_num(p, number_list)
            add_runs(p, text, doc)
            i += 1
            continue

        text = s
        while i + 1 < len(lines):
            nxt = lines[i + 1].strip()
            if not nxt or nxt.startswith(('#', '|', '```', '-', '*', '---', '![')) or re.match(r'^\d+\.\s', nxt):
                break
            text += ' ' + nxt
            i += 1
        p = doc.add_paragraph(style=doc.styles['Body Text'])
        add_runs(p, text, doc)
        number_list = None
        i += 1

    # Титульник занимает страницу целиком: новую страницу начинает первый заголовок текста
    doc.paragraphs[n_title].paragraph_format.page_break_before = True
    doc.save(DST)
    print('saved:', DST)
    print('титульник: лаба=%s, дисциплина=%s, руководитель=%s' % (done['lab'], done['disc'], done['ruk']))


main()
