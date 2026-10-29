# -*- coding: utf-8 -*-
"""Схема слоёв сервиса и отображений данных -> layers.png"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layers.png')

DARK, LIGHT, GRAY, ACCENT = '#2F4858', '#EEF2F5', '#4B5563', '#B23A48'
W, H, GAP = 9.0, 1.25, 1.35            # ширина и высота блока слоя, промежуток
MX, MW = W + 1.5, 5.9                  # левый край и ширина блока маппера

LAYERS = [
    ('Клиент', 'Swagger UI, Postman, другие сервисы'),
    ('Controller', 'приём запроса, проверка DTO, выбор кода ответа'),
    ('Service', 'бизнес-правила, поля сервера (id, время), конфликты'),
    ('DAO', 'интерфейс CrudDao, реализация на DataManager JMIX'),
    ('База данных', 'HSQLDB, схема из ЛР2, миграции Liquibase'),
]
# подписи стрелок между слоями: (вниз — запрос, вверх — ответ)
FLOWS = [
    ('JSON → SubjectDto', 'Subject → JSON'),
    ('SubjectDto (record)', 'Subject (record)'),
    ('SubjectEntity', 'SubjectEntity'),
    ('SQL', 'строки таблицы'),
]

fig, ax = plt.subplots(figsize=(13, 9.6), dpi=200)
ax.set_aspect('equal')
ax.axis('off')


def top(i):
    return -i * (H + GAP)


def layer_box(i, title, text):
    y = top(i)
    dark = 0 < i < len(LAYERS) - 1
    ax.add_patch(FancyBboxPatch((0, y - H), W, H, boxstyle='round,pad=0.02,rounding_size=0.12',
                                facecolor=DARK if dark else LIGHT, edgecolor=DARK, lw=1.6))
    ax.text(0.3, y - 0.42, title, ha='left', va='center', fontsize=15, fontweight='bold',
            color='white' if dark else DARK)
    ax.text(0.3, y - 0.9, text, ha='left', va='center', fontsize=11.5,
            color='#DCE3E8' if dark else GRAY)


def arrow(x1, y1, x2, y2, both=False):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='<|-|>' if both else '-|>',
                                 mutation_scale=16, lw=1.6, color=DARK, shrinkA=0, shrinkB=0))


for i, (title, text) in enumerate(LAYERS):
    layer_box(i, title, text)

for i, (down, up) in enumerate(FLOWS):
    y_from, y_to = top(i) - H, top(i + 1)
    xd, xu = W * 0.3, W * 0.7
    arrow(xd, y_from - 0.08, xd, y_to + 0.08)
    arrow(xu, y_to + 0.08, xu, y_from - 0.08)
    mid = (y_from + y_to) / 2
    ax.text(xd - 0.15, mid, down, ha='right', va='center', fontsize=11.5, color=ACCENT, fontweight='bold')
    ax.text(xu + 0.15, mid, up, ha='left', va='center', fontsize=11.5, color=ACCENT, fontweight='bold')

# маппер рядом с сервисом
ys = top(2)
ax.add_patch(FancyBboxPatch((MX, ys - H), MW, H, boxstyle='round,pad=0.02,rounding_size=0.12',
                            facecolor='white', edgecolor=DARK, lw=1.6, linestyle='--'))
ax.text(MX + 0.25, ys - 0.42, 'Mapper (MapStruct)', ha='left', va='center',
        fontsize=14, fontweight='bold', color=DARK)
ax.text(MX + 0.25, ys - 0.9, 'чистые функции: DTO → Entity → Model', ha='left', va='center',
        fontsize=11, color=GRAY)
arrow(W + 0.08, ys - H / 2, MX - 0.08, ys - H / 2, both=True)

# легенда отображений данных
lx, ly = MX, top(3) - 0.1
ax.text(lx, ly, 'Отображения данных', fontsize=13, fontweight='bold', color=DARK, va='top')
for k, (name, desc) in enumerate([
        ('SubjectDto', 'запрос клиента, без id'),
        ('SubjectEntity', 'строка таблицы (JMIX)'),
        ('Subject', 'бизнес-модель, ответ'),
        ('record', 'иммутабельный объект')]):
    yy = ly - 0.62 - k * 0.5
    ax.text(lx, yy, name, fontsize=11.5, fontweight='bold', color=ACCENT, va='center')
    ax.text(lx + 2.7, yy, '— ' + desc, fontsize=11.5, color=DARK, va='center')

ax.set_xlim(-0.3, MX + MW + 0.3)
ax.set_ylim(top(len(LAYERS) - 1) - H - 0.3, 0.3)
plt.savefig(OUT, bbox_inches='tight', pad_inches=0.15, facecolor='white')
print('saved', OUT)
