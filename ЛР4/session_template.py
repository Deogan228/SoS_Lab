# -*- coding: utf-8 -*-
"""Шаблон DOCX отчёта по сеансу мониторинга для модуля JMIX Reports (движок YARG).

Запуск (из папки СОС): python ЛР4/session_template.py
Результат: ЛР4/ems/src/main/resources/com/ems/report/session-report.docx

Синтаксис шаблона:
  ${Бэнд.поле}  — значение поля бэнда в тексте (бэнд Session — одна строка);
  ##band=Бэнд   — метка в любой ячейке первой строки (шапки) таблицы: таблица выводит этот
                  бэнд, а первая строка с полями ${поле} повторяется для каждой строки бэнда.
"""
import os

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

DST = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   'ems', 'src', 'main', 'resources', 'com', 'ems', 'report', 'session-report.docx')
FONT = 'Times New Roman'
BLACK = RGBColor(0, 0, 0)
GRAY = RGBColor(0x59, 0x59, 0x59)
HEAD_FILL = 'D9E2F3'
LABEL_FILL = 'F2F2F2'
TEXT_WIDTH_CM = 17.0                     # A4 21 см минус поля 2,5 и 1,5 см


# ---------------------------------------------------------------- оформление
def set_fonts(rpr):
    """Только Times New Roman: явное имя шрифта и без шрифтов темы (они важнее имени)."""
    fonts = rpr.find(qn('w:rFonts'))
    if fonts is None:
        fonts = OxmlElement('w:rFonts')
        rpr.insert(0, fonts)
    for attr in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        fonts.attrib.pop(qn(attr), None)
    for attr in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        fonts.set(qn(attr), FONT)


def define_styles(doc):
    defaults = doc.styles.element.find(qn('w:docDefaults')).find(qn('w:rPrDefault')).find(qn('w:rPr'))
    set_fonts(defaults)
    lang = defaults.find(qn('w:lang'))
    if lang is None:
        lang = OxmlElement('w:lang')
        defaults.append(lang)
    lang.set(qn('w:val'), 'ru-RU')

    normal = doc.styles['Normal']
    set_fonts(normal.element.get_or_add_rPr())
    normal.font.size = Pt(12)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.15

    heading = doc.styles['Heading 1']
    set_fonts(heading.element.get_or_add_rPr())
    heading.font.size = Pt(13)
    heading.font.bold = True
    heading.font.color.rgb = BLACK
    heading.paragraph_format.space_before = Pt(14)
    heading.paragraph_format.space_after = Pt(6)
    heading.paragraph_format.keep_with_next = True


def shade(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), fill)
    tcpr.append(shd)


def write(cell, text, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT):
    """Весь текст ячейки — один фрагмент: метка ${...} не должна разрываться на части."""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.bold = bold


def table(doc, widths):
    t = doc.add_table(rows=0, cols=len(widths))
    t.style = doc.styles['Table Grid']
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    t._tbl.tblPr.append(layout)
    for gc, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), widths):
        gc.set(qn('w:w'), str(int(w * 567)))
    return t


def add_row(t, widths, cells, bold=False, fill=None, aligns=None, header=False):
    row = t.add_row()
    trpr = row._tr.get_or_add_trPr()
    trpr.append(OxmlElement('w:cantSplit'))
    if header:
        trpr.append(OxmlElement('w:tblHeader'))
    for j, (cell, text) in enumerate(zip(row.cells, cells)):
        cell.width = Cm(widths[j])
        write(cell, text, bold, aligns[j] if aligns else WD_ALIGN_PARAGRAPH.LEFT)
        if fill:
            shade(cell, fill)


def heading(doc, text):
    doc.add_paragraph(text, style=doc.styles['Heading 1'])


def labeled(doc, label, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    p.add_run(label + ': ').bold = True
    p.add_run(value)


# ---------------------------------------------------------------- шаблон
def main():
    doc = Document()
    define_styles(doc)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin, sec.right_margin = Cm(2.5), Cm(1.5)
    sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)
    doc.core_properties.title = 'Отчёт по сеансу мониторинга'
    doc.core_properties.author = 'Сервис мониторинга эмоций'

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run('Отчёт по сеансу мониторинга эмоций')
    run.bold = True
    run.font.size = Pt(16)
    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub.paragraph_format.space_after = Pt(6)
    run = sub.add_run('Сформирован ${Session.generatedAt}')
    run.font.size = Pt(11)
    run.font.color.rgb = GRAY

    # 1. Сведения — поля бэнда Session в обычной таблице «название — значение»
    heading(doc, '1. Сведения о сеансе')
    widths = [5.5, 11.5]
    info = table(doc, widths)
    for label, value in (
            ('Субъект', '${Session.subject}'),
            ('Дата рождения', '${Session.birthDate}'),
            ('Устройство', '${Session.deviceModel}'),
            ('Серийный номер', '${Session.serialNumber}'),
            ('Тип устройства', '${Session.deviceKind}'),
            ('Размещение устройства', '${Session.location}'),
            ('Идентификатор сеанса', '${Session.sessionId}'),
            ('Начало', '${Session.started}'),
            ('Окончание', '${Session.finished}'),
            ('Длительность', '${Session.duration}'),
            ('Состояние', '${Session.status}'),
            ('Загрузок данных', '${Session.recordings}')):
        add_row(info, widths, [label, value])
        shade(info.rows[-1].cells[0], LABEL_FILL)

    # 2. Распознанные эмоции — строка-шаблон бэнда Emotions
    heading(doc, '2. Распознанные эмоции')
    widths = [1.2, 3.8, 3.6, 3.2, 5.2]
    center = WD_ALIGN_PARAGRAPH.CENTER
    left = WD_ALIGN_PARAGRAPH.LEFT
    aligns = [center, center, left, center, left]
    emotions = table(doc, widths)
    add_row(emotions, widths, ['№', 'Время', 'Эмоция', 'Уверенность', '##band=Emotions Файл'],
            bold=True, fill=HEAD_FILL, aligns=[center] * 5, header=True)
    add_row(emotions, widths, ['${n}', '${time}', '${emotion}', '${confidence}', '${file}'],
            aligns=aligns)

    # 3. Сводка — строка-шаблон бэнда Summary
    heading(doc, '3. Сводка по эмоциям')
    widths = [5.0, 3.4, 3.4, 5.2]
    aligns = [left, center, center, center]
    summary = table(doc, widths)
    add_row(summary, widths, ['##band=Summary Эмоция', 'Количество', 'Доля', 'Средняя уверенность'],
            bold=True, fill=HEAD_FILL, aligns=[center] * 4, header=True)
    add_row(summary, widths, ['${emotion}', '${count}', '${share}', '${avgConfidence}'],
            aligns=aligns)

    # 4. Итоги — снова поля бэнда Session
    heading(doc, '4. Итоги')
    labeled(doc, 'Всего распознаваний', '${Session.total}')
    labeled(doc, 'Средняя уверенность', '${Session.avgConfidence}')
    labeled(doc, 'Преобладающая эмоция', '${Session.dominant}')

    os.makedirs(os.path.dirname(DST), exist_ok=True)
    doc.save(DST)
    print('saved:', DST)


main()
