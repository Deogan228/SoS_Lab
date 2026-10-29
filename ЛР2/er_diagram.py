# -*- coding: utf-8 -*-
"""Рисует ER-диаграмму базы данных сервиса мониторинга эмоций -> er_diagram.png"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'er_diagram.png')

# ---------- размеры ----------
W, HDR, ROW = 4.25, 0.58, 0.40      # ширина таблицы, высота заголовка, высота строки
GAP, VGAP = 1.6, 1.2              # отступы между колонками и рядами
C = [0, W + GAP, 2 * (W + GAP)]   # x левого края колонок

# ---------- цвета ----------
DARK, GRAY, LINE = '#2F4858', '#6B7280', '#D9DEE3'
TAG = {'PK': ('#F2C14E', DARK), 'FK': ('#5DA9E9', 'white'), 'UQ': ('#8BC34A', 'white')}
ACCENT = '#B23A48'

# ---------- таблицы: (ключ, колонка, тип) ----------
T = {
    'subject': [('PK', 'id', 'uuid'), ('', 'full_name', 'varchar(255)'),
                ('', 'birth_date', 'date')],
    'device': [('PK', 'id', 'uuid'), ('UQ', 'serial_number', 'varchar(64)'),
               ('', 'model', 'varchar(128)'), ('', 'kind', 'varchar(16)'),
               ('', 'status', 'varchar(16)'), ('', 'location', 'varchar(255)'),
               ('', 'registered_at', 'timestamptz')],
    'monitoring_session': [('PK', 'id', 'uuid'), ('FK', 'subject_id', 'uuid'),
                           ('FK', 'device_id', 'uuid'), ('', 'started_at', 'timestamptz'),
                           ('', 'finished_at', 'timestamptz'), ('', 'status', 'varchar(16)')],
    'recording': [('PK', 'id', 'uuid'), ('FK', 'session_id', 'uuid'),
                  ('', 'file_ref', 'varchar(1024)'), ('', 'file_name', 'varchar(255)'),
                  ('', 'media_type', 'varchar(64)'), ('', 'size_bytes', 'bigint'),
                  ('', 'captured_at', 'timestamptz'), ('', 'uploaded_at', 'timestamptz'),
                  ('', 'status', 'varchar(16)'), ('', 'error_message', 'text')],
    'emotion_record': [('PK', 'id', 'uuid'), ('FK', 'recording_id', 'uuid'),
                       ('FK', 'emotion_type_id', 'bigint'), ('', 'detected_at', 'timestamptz'),
                       ('', 'confidence', 'real')],
    'emotion_type': [('PK', 'id', 'bigint'), ('UQ', 'code', 'varchar(32)'),
                     ('', 'name', 'varchar(64)')],
}


def h(name):
    return HDR + len(T[name]) * ROW


row1_h = max(h('subject'), h('monitoring_session'), h('device'))
Y1 = 0.0
Y2 = -(row1_h + VGAP)
POS = {  # (x левого края, y верхнего края)
    'subject': (C[0], Y1),
    'monitoring_session': (C[1], Y1),
    'device': (C[2], Y1),
    'emotion_record': (C[0], Y2),
    'recording': (C[1], Y2),
    'emotion_type': (C[0], Y2 - h('emotion_record') - 1.0),
}


def row_y(name, col):
    """y центра строки с колонкой col в таблице name"""
    x, y = POS[name]
    i = [c[1] for c in T[name]].index(col)
    return y - HDR - ROW * (i + 0.5)


fig, ax = plt.subplots(figsize=(13, 9.2), dpi=200)
ax.set_aspect('equal')
ax.axis('off')


def draw_table(name):
    x, y = POS[name]
    cols = T[name]
    H = h(name)
    ax.add_patch(Rectangle((x, y - H), W, H, facecolor='white', edgecolor=DARK, lw=1.4, zorder=2))
    ax.add_patch(Rectangle((x, y - HDR), W, HDR, facecolor=DARK, edgecolor=DARK, lw=1.4, zorder=3))
    ax.text(x + W / 2, y - HDR / 2, name, ha='center', va='center', color='white',
            fontsize=14.5, fontweight='bold', zorder=4)
    for i, (key, col, typ) in enumerate(cols):
        cy = y - HDR - ROW * (i + 0.5)
        if i > 0:
            ax.plot([x, x + W], [cy + ROW / 2] * 2, color=LINE, lw=0.8, zorder=3)
        if key:
            bg, fg = TAG[key]
            ax.add_patch(FancyBboxPatch((x + 0.1, cy - 0.13), 0.5, 0.26,
                                        boxstyle='round,pad=0.01,rounding_size=0.05',
                                        facecolor=bg, edgecolor='none', zorder=4))
            ax.text(x + 0.35, cy, key, ha='center', va='center', fontsize=8.5,
                    fontweight='bold', color=fg, zorder=5)
        ax.text(x + 0.72, cy, col, ha='left', va='center', fontsize=12,
                color=DARK, fontweight='bold' if key == 'PK' else 'normal', zorder=4)
        ax.text(x + W - 0.1, cy, typ, ha='right', va='center', fontsize=10.5,
                color=GRAY, zorder=4)


def label(x, y, text, ha):
    ax.text(x, y + 0.13, text, ha=ha, va='bottom', fontsize=12, fontweight='bold',
            color=ACCENT, zorder=6)


def elbow(x1, y1, x2, y2, l1, l2):
    """связь из точки (x1,y1) в (x2,y2) с изломом посередине; l1 у начала, l2 у конца"""
    xm = (x1 + x2) / 2
    ax.plot([x1, xm, xm, x2], [y1, y1, y2, y2], color=DARK, lw=1.6, zorder=1,
            solid_joinstyle='miter')
    left_to_right = x2 > x1
    label(x1 + (0.12 if left_to_right else -0.12), y1, l1, 'left' if left_to_right else 'right')
    label(x2 + (-0.12 if left_to_right else 0.12), y2, l2, 'right' if left_to_right else 'left')


def vertical(x, y_top, y_bot, l_top, l_bot):
    ax.plot([x, x], [y_top, y_bot], color=DARK, lw=1.6, zorder=1)
    ax.text(x + 0.12, y_top - 0.12, l_top, ha='left', va='top', fontsize=12,
            fontweight='bold', color=ACCENT, zorder=6)
    ax.text(x + 0.12, y_bot + 0.12, l_bot, ha='left', va='bottom', fontsize=12,
            fontweight='bold', color=ACCENT, zorder=6)


for n in T:
    draw_table(n)

# subject (1) — (0..N) monitoring_session
elbow(C[0] + W, row_y('subject', 'id'), C[1], row_y('monitoring_session', 'subject_id'), '1', '0..N')
# device (1) — (0..N) monitoring_session
elbow(C[2], row_y('device', 'id'), C[1] + W, row_y('monitoring_session', 'device_id'), '1', '0..N')
# monitoring_session (1) — (0..N) recording
xs = C[1] + W / 2
vertical(xs, Y1 - h('monitoring_session'), Y2, '1', '0..N')
# recording (1) — (0..N) emotion_record
elbow(C[1], row_y('recording', 'id'), C[0] + W, row_y('emotion_record', 'recording_id'), '1', '0..N')
# emotion_type (1) — (0..N) emotion_record   (снизу вверх)
xe = C[0] + W / 2
et_top = POS['emotion_type'][1]
er_bot = Y2 - h('emotion_record')
vertical(xe, er_bot, et_top, '0..N', '1')

# ---------- легенда ----------
lx, ly = C[2] + 0.1, Y2 - 0.1
legend = [('PK', 'первичный ключ'), ('FK', 'внешний ключ'), ('UQ', 'уникальное значение')]
ax.text(lx, ly, 'Обозначения', fontsize=12.5, fontweight='bold', color=DARK, va='top')
for i, (k, txt) in enumerate(legend):
    yy = ly - 0.6 - i * 0.48
    bg, fg = TAG[k]
    ax.add_patch(FancyBboxPatch((lx, yy - 0.13), 0.5, 0.26,
                                boxstyle='round,pad=0.01,rounding_size=0.05',
                                facecolor=bg, edgecolor='none'))
    ax.text(lx + 0.25, yy, k, ha='center', va='center', fontsize=8.5, fontweight='bold', color=fg)
    ax.text(lx + 0.8, yy, '— ' + txt, ha='left', va='center', fontsize=12, color=DARK)
yy = ly - 0.6 - 3 * 0.48
ax.text(lx, yy, '1', ha='left', va='center', fontsize=12, fontweight='bold', color=ACCENT)
ax.text(lx + 0.8, yy, '— ровно одна запись', ha='left', va='center', fontsize=12, color=DARK)
yy -= 0.48
ax.text(lx, yy, '0..N', ha='left', va='center', fontsize=12, fontweight='bold', color=ACCENT)
ax.text(lx + 0.8, yy, '— ноль или много записей', ha='left', va='center', fontsize=12, color=DARK)

bottom = min(POS[n][1] - h(n) for n in T)
ax.set_xlim(-0.3, C[2] + W + 0.3)
ax.set_ylim(bottom - 0.3, 0.3)
plt.savefig(OUT, bbox_inches='tight', pad_inches=0.15, facecolor='white')
print('saved', OUT)
