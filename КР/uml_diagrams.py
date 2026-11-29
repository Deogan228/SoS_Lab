# -*- coding: utf-8 -*-
"""UML-диаграммы курсовой работы -> diagrams/*.png

class_diagram.png      — диаграмма классов ресурсов, доступных внешним системам
sequence_diagram.png   — диаграмма взаимодействия (последовательности): сеанс мониторинга
component_diagram.png  — диаграмма компонентов сервиса
deployment_diagram.png — диаграмма размещения

Запуск: python uml_diagrams.py
"""
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams')

# цвета — как на ER-диаграмме и схеме слоёв из ЛР2 и ЛР3
DARK, LIGHT, GRAY, PALE = '#2F4858', '#EEF2F5', '#4B5563', '#F7F9FA'
LW = 1.1


# ---------------------------------------------------------------- общее
def canvas(w, h):
    """Холст, на котором 1 единица координат = 1 дюйм."""
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis('off')
    return fig, ax


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    fig.savefig(os.path.join(OUT, name), dpi=200, facecolor='white')
    plt.close(fig)
    print('saved', name)


def text(ax, x, y, s, fs=9, ha='center', va='center', color='black', **kw):
    ax.text(x, y, s, fontsize=fs, ha=ha, va=va, color=color, zorder=6, **kw)


def _unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    return dx / d, dy / d


def polyline(ax, pts, dashed=False, lw=LW):
    xs, ys = zip(*pts)
    ax.add_line(Line2D(xs, ys, color=DARK, lw=lw, ls=(0, (5, 3)) if dashed else '-', zorder=4))


def open_head(ax, tip, frm, size=0.13):
    ux, uy = _unit(frm, tip)
    nx, ny = -uy, ux
    a = (tip[0] - ux * size + nx * size * 0.5, tip[1] - uy * size + ny * size * 0.5)
    b = (tip[0] - ux * size - nx * size * 0.5, tip[1] - uy * size - ny * size * 0.5)
    ax.add_line(Line2D([a[0], tip[0], b[0]], [a[1], tip[1], b[1]], color=DARK, lw=LW, zorder=4))


def filled_head(ax, tip, frm, size=0.13):
    ux, uy = _unit(frm, tip)
    nx, ny = -uy, ux
    ax.add_patch(Polygon([tip,
                          (tip[0] - ux * size + nx * size * 0.4, tip[1] - uy * size + ny * size * 0.4),
                          (tip[0] - ux * size - nx * size * 0.4, tip[1] - uy * size - ny * size * 0.4)],
                         closed=True, fc=DARK, ec=DARK, lw=LW, zorder=4))


def dependency(ax, pts):
    """Зависимость: пунктир с открытой стрелкой на последней точке."""
    polyline(ax, pts, dashed=True)
    open_head(ax, pts[-1], pts[-2])


def note(ax, x, y, w, h, lines, fs=8.5, fold=0.14):
    """Примечание UML — прямоугольник с загнутым углом."""
    ax.add_patch(Polygon([(x, y), (x + w, y), (x + w, y + h - fold), (x + w - fold, y + h), (x, y + h)],
                         closed=True, fc='#FFFBEA', ec=DARK, lw=1.0, zorder=5))
    ax.add_line(Line2D([x + w - fold, x + w - fold, x + w], [y + h, y + h - fold, y + h - fold],
                       color=DARK, lw=1.0, zorder=5))
    for i, s in enumerate(lines):
        text(ax, x + 0.12, y + h - 0.2 - i * 0.19, s, fs=fs, ha='left', color=DARK)


# ---------------------------------------------------------------- диаграмма классов
ATTR_H = 0.19


def class_height(attrs, stereo):
    return 0.38 + (0.2 if stereo else 0) + 0.1 + len(attrs) * ATTR_H


def uml_class(ax, x, top, w, name, attrs, stereo=None):
    head = 0.38 + (0.2 if stereo else 0)
    total = class_height(attrs, stereo)
    ax.add_patch(Rectangle((x, top - total), w, total, fc='white', ec=DARK, lw=1.2, zorder=2))
    ax.add_patch(Rectangle((x, top - head), w, head, fc=LIGHT, ec=DARK, lw=1.2, zorder=2))
    y = top - 0.07
    if stereo:
        text(ax, x + w / 2, y - 0.1, '«%s»' % stereo, fs=8, color=GRAY)
        y -= 0.2
    text(ax, x + w / 2, y - 0.13, name, fs=10, weight='bold', color=DARK)
    for i, a in enumerate(attrs):
        text(ax, x + 0.09, top - head - 0.05 - (i + 0.5) * ATTR_H, a, fs=9, ha='left')
    return top - total


def mult(ax, x, y, s, ha='left', va='bottom'):
    text(ax, x, y, s, fs=8.5, ha=ha, va=va, color=DARK)


def composition(ax, whole, part):
    """Композиция по вертикали: ромб у целого (whole — точка на нижней грани)."""
    ux, uy = _unit(whole, part)
    nx, ny = -uy, ux
    L, W = 0.24, 0.13
    tip = (whole[0] + ux * L, whole[1] + uy * L)
    ax.add_patch(Polygon([whole,
                          (whole[0] + ux * L / 2 + nx * W / 2, whole[1] + uy * L / 2 + ny * W / 2),
                          tip,
                          (whole[0] + ux * L / 2 - nx * W / 2, whole[1] + uy * L / 2 - ny * W / 2)],
                         closed=True, fc=DARK, ec=DARK, lw=LW, zorder=4))
    polyline(ax, [tip, part])


SUBJECT = ['id : UUID', 'fullName : String', 'birthDate : LocalDate']
SESSION = ['id : UUID', 'subjectId : UUID', 'deviceId : UUID', 'startedAt : OffsetDateTime',
           'finishedAt : OffsetDateTime', 'status : SessionStatus']
DEVICE = ['id : UUID', 'serialNumber : String', 'model : String', 'kind : DeviceKind',
          'status : DeviceStatus', 'location : String', 'registeredAt : OffsetDateTime']
RECORDING = ['id : UUID', 'sessionId : UUID', 'fileName : String', 'mediaType : String',
             'sizeBytes : Long', 'capturedAt : OffsetDateTime', 'uploadedAt : OffsetDateTime',
             'status : RecordingStatus', 'errorMessage : String']
EMOTION_RECORD = ['id : UUID', 'sessionId : UUID', 'recordingId : UUID', 'emotionTypeId : Long',
                  'detectedAt : OffsetDateTime', 'confidence : Float']
EMOTION_TYPE = ['id : Long', 'code : String', 'name : String']
REPORT = ['сведения о сеансе', 'распознанные эмоции [*]', 'сводка по эмоциям [*]', 'итоги']
DEVICE_KIND = ['camera', 'microphone', 'wristband', 'eeg']
DEVICE_STATUS = ['available', 'busy', 'offline']
SESSION_STATUS = ['created', 'processing', 'completed', 'failed']
RECORDING_STATUS = ['pending', 'processing', 'processed', 'failed']


def class_diagram():
    w, c1, c2, c3 = 2.35, 0.2, 3.15, 6.1
    gap = 0.66
    # вертикальная раскладка: верх ряда A = 0, вниз — отрицательные координаты
    a = 0.0
    b = a - class_height(SESSION, None) - gap                     # верх ряда B
    c = b - class_height(RECORDING, None) - gap                    # верх EmotionRecord
    dk_bottom = b - class_height(DEVICE_KIND, 'enumeration')
    ds_top = dk_bottom - 0.28
    et_top = ds_top - class_height(DEVICE_STATUS, 'enumeration') - 0.28
    rep_bottom = b - class_height(REPORT, 'документ')
    ss_top = rep_bottom - 0.28
    rs_top = ss_top - class_height(SESSION_STATUS, 'enumeration') - 0.28
    low = min(c - class_height(EMOTION_RECORD, None), et_top - class_height(EMOTION_TYPE, None),
              rs_top - class_height(RECORDING_STATUS, 'enumeration'))
    H = -low + 0.5
    off = H - 0.25                                                  # сдвиг в координаты холста

    fig, ax = canvas(8.6, H)
    Y = lambda y: y + off

    subj_bottom = uml_class(ax, c1, Y(a), w, 'Subject', SUBJECT)
    sess_bottom = uml_class(ax, c2, Y(a), w, 'Session', SESSION)
    uml_class(ax, c3, Y(a), w, 'Device', DEVICE)
    uml_class(ax, c1, Y(b), w, 'SessionReport', REPORT, 'документ DOCX')
    rec_bottom = uml_class(ax, c2, Y(b), w, 'Recording', RECORDING)
    uml_class(ax, c3, Y(b), w, 'DeviceKind', DEVICE_KIND, 'enumeration')
    uml_class(ax, c3, Y(ds_top), w, 'DeviceStatus', DEVICE_STATUS, 'enumeration')
    uml_class(ax, c2, Y(c), w, 'EmotionRecord', EMOTION_RECORD)
    uml_class(ax, c3, Y(et_top), w, 'EmotionType', EMOTION_TYPE)
    uml_class(ax, c1, Y(ss_top), w, 'SessionStatus', SESSION_STATUS, 'enumeration')
    uml_class(ax, c1, Y(rs_top), w, 'RecordingStatus', RECORDING_STATUS, 'enumeration')

    # Subject 1 — 0..* Session, Device 1 — 0..* Session
    y = Y(a) - 0.62
    polyline(ax, [(c1 + w, y), (c2, y)])
    mult(ax, c1 + w + 0.05, y + 0.03, '1')
    mult(ax, c2 - 0.05, y + 0.03, '0..*', ha='right')
    polyline(ax, [(c3, y), (c2 + w, y)])
    mult(ax, c3 - 0.05, y + 0.03, '1', ha='right')
    mult(ax, c2 + w + 0.05, y + 0.03, '0..*')

    # Session ◆— Recording ◆— EmotionRecord: удаляются вместе с сеансом
    x = c2 + w / 2
    composition(ax, (x, sess_bottom), (x, Y(b)))
    mult(ax, x + 0.08, sess_bottom - 0.3, '1', va='center')
    mult(ax, x + 0.08, Y(b) + 0.05, '0..*')
    composition(ax, (x, rec_bottom), (x, Y(c)))
    mult(ax, x + 0.08, rec_bottom - 0.3, '1', va='center')
    mult(ax, x + 0.08, Y(c) + 0.05, '0..*')

    # EmotionType 1 — 0..* EmotionRecord
    y = Y(et_top) - 0.45
    polyline(ax, [(c3, y), (c2 + w, y)])
    mult(ax, c3 - 0.05, y + 0.03, '1', ha='right')
    mult(ax, c2 + w + 0.05, y + 0.03, '0..*')

    # отчёт формируется по сеансу
    y = subj_bottom - 0.33
    xr = c1 + w * 0.7
    dependency(ax, [(xr, Y(b)), (xr, y), (c2, y)])
    text(ax, (xr + c2) / 2 - 0.08, y + 0.04, '«формируется по»', fs=8, va='bottom', color=DARK)

    save(fig, 'class_diagram.png')


# ---------------------------------------------------------------- диаграмма взаимодействия
def actor(ax, x, top, label, fs=11):
    r = 0.11
    cy = top - r
    ax.add_patch(Circle((x, cy), r, fc='white', ec=DARK, lw=1.2, zorder=5))
    neck, hip = cy - r, cy - r - 0.26
    for xs, ys in (([x, x], [neck, hip]), ([x - 0.17, x + 0.17], [neck - 0.09, neck - 0.09]),
                   ([x, x - 0.14], [hip, hip - 0.2]), ([x, x + 0.14], [hip, hip - 0.2])):
        ax.add_line(Line2D(xs, ys, color=DARK, lw=1.2, zorder=5))
    text(ax, x, hip - 0.32, label, fs=fs, weight='bold', color=DARK)
    return hip - 0.48


def sequence_diagram():
    W, H = 10.4, 8.55
    fig, ax = canvas(W, H)

    # рамка взаимодействия sd
    ax.add_patch(Rectangle((0.08, 0.08), W - 0.16, H - 0.16, fc='none', ec=DARK, lw=1.0))
    ax.add_patch(Polygon([(0.08, H - 0.08), (2.75, H - 0.08), (2.75, H - 0.3), (2.6, H - 0.42), (0.08, H - 0.42)],
                         closed=True, fc=LIGHT, ec=DARK, lw=1.0))
    text(ax, 0.18, H - 0.25, 'sd Сеанс мониторинга', fs=10.5, ha='left', weight='bold', color=DARK)

    top = H - 0.55
    client_x = 0.7
    life_bottom = 0.3
    head_bottom = actor(ax, client_x, top, 'Клиент')
    polyline(ax, [(client_x, head_bottom), (client_x, life_bottom)], dashed=True, lw=0.9)

    heads = [('Device', '/devices'), ('Subject', '/subjects'), ('Session', '/sessions'),
             ('Recording', '/recordings'), ('EmotionRecord', '/emotion-records'),
             ('SessionReport', '/sessions/{id}/report')]
    xs = {}
    for k, (name, uri) in enumerate(heads):
        x = 2.05 + k * 1.5
        xs[name] = x
        ax.add_patch(Rectangle((x - 0.71, top - 0.6), 1.42, 0.6, fc=LIGHT, ec=DARK, lw=1.2, zorder=5))
        text(ax, x, top - 0.2, name, fs=11, weight='bold', color=DARK)
        text(ax, x, top - 0.43, uri, fs=8.5, color=GRAY)
        polyline(ax, [(x, top - 0.6), (x, life_bottom)], dashed=True, lw=0.9)

    steps = [
        ('Device', 'POST /devices', '201: Device'),
        ('Subject', 'POST /subjects', '201: Subject'),
        ('Session', 'POST /sessions {subjectId, deviceId}', '201: Session (status = created)'),
        ('note', ['Данные в сеанс загружает и распознаёт внешний модуль распознавания',
                  '(в API из ЛР1 — POST /sessions/{sessionId}/recordings)']),
        ('Recording', 'GET /sessions/{id}/recordings', '200: Recording[ ]'),
        ('EmotionRecord', 'GET /emotion-records?sessionId={id}', '200: EmotionRecord[ ]'),
        ('Session', 'POST /sessions/{id}/close', '200: Session (status = completed)'),
        ('SessionReport', 'GET /sessions/{id}/report', '200: файл DOCX'),
    ]
    y = top - 1.25
    bar = 0.06
    label_box = dict(fc='white', ec='none', pad=0.6)
    for target, *rest in steps:
        if target == 'note':
            note(ax, xs['Session'] - 0.6, y - 0.55, 5.2, 0.55, rest[0], fs=9)
            y -= 0.85
            continue
        req, resp = rest
        x = xs[target]
        y_resp = y - 0.38
        ax.add_patch(Rectangle((x - bar, y_resp), 2 * bar, y - y_resp, fc=LIGHT, ec=DARK, lw=1.0, zorder=5))
        polyline(ax, [(client_x, y), (x - bar, y)])
        filled_head(ax, (x - bar, y), (client_x, y))
        polyline(ax, [(x - bar, y_resp), (client_x, y_resp)], dashed=True)
        open_head(ax, (client_x, y_resp), (x, y_resp))
        text(ax, client_x + 0.15, y + 0.06, req, fs=10, ha='left', va='bottom', bbox=label_box)
        text(ax, client_x + 0.15, y_resp + 0.06, resp, fs=10, ha='left', va='bottom', color=GRAY, bbox=label_box)
        y = y_resp - 0.42

    save(fig, 'sequence_diagram.png')


# ---------------------------------------------------------------- диаграмма компонентов
def component(ax, x, y, w, h, name, lines=(), fs=9.5, fill='white'):
    ax.add_patch(Rectangle((x, y), w, h, fc=fill, ec=DARK, lw=1.2, zorder=2))
    ix, iy = x + w - 0.24, y + h - 0.19                   # значок компонента
    ax.add_patch(Rectangle((ix, iy), 0.16, 0.12, fc='white', ec=DARK, lw=0.9, zorder=3))
    for dy in (0.015, 0.065):
        ax.add_patch(Rectangle((ix - 0.04, iy + dy), 0.08, 0.035, fc='white', ec=DARK, lw=0.9, zorder=4))
    rows = [(s, True) for s in name.split('\n')] + [(s, False) for s in lines]
    step = 0.165
    ty = min(y + h / 2 + (len(rows) - 1) * step / 2, y + h - 0.27)
    for i, (s, bold) in enumerate(rows):
        text(ax, x + w / 2, ty - i * step, s, fs=fs if bold else fs - 1.5,
             weight='bold' if bold else 'normal', color=DARK if bold else GRAY)


def package(ax, x, y, w, h, name, fs=8.5):
    tab_w = len(name) * 0.064 + 0.25
    ax.add_patch(Rectangle((x, y + h), tab_w, 0.22, fc=PALE, ec=DARK, lw=1.0, zorder=1))
    text(ax, x + 0.1, y + h + 0.11, name, fs=fs, ha='left', weight='bold', color=DARK)
    ax.add_patch(Rectangle((x, y), w, h, fc=PALE, ec=DARK, lw=1.0, zorder=1))


R = 0.085


def lollipop(ax, cx, cy, label=None, side='right', fs=8.5):
    ax.add_patch(Circle((cx, cy), R, fc='white', ec=DARK, lw=1.2, zorder=5))
    if label:
        dx = (R + 0.07) * (1 if side == 'right' else -1)
        text(ax, cx + dx, cy, label, fs=fs, ha='left' if side == 'right' else 'right', color=DARK)


def database(ax, x, y, w, h, lines, fs=9.5):
    e = 0.18
    ax.add_patch(Ellipse((x + w / 2, y + e / 2), w, e, fc='white', ec=DARK, lw=1.2, zorder=2))
    ax.add_patch(Rectangle((x, y + e / 2), w, h - e, fc='white', ec='none', zorder=3))
    ax.add_line(Line2D([x, x], [y + e / 2, y + h - e / 2], color=DARK, lw=1.2, zorder=4))
    ax.add_line(Line2D([x + w, x + w], [y + e / 2, y + h - e / 2], color=DARK, lw=1.2, zorder=4))
    ax.add_patch(Ellipse((x + w / 2, y + h - e / 2), w, e, fc=LIGHT, ec=DARK, lw=1.2, zorder=4))
    for i, s in enumerate(lines):
        text(ax, x + w / 2, y + h / 2 - 0.08 - i * 0.18, s, fs=fs if i == 0 else fs - 1.5,
             weight='bold' if i == 0 else 'normal', color=DARK if i == 0 else GRAY)


def component_diagram():
    W, H = 8.0, 10.6
    fig, ax = canvas(W, H)
    L, LW_ = 0.45, 2.85                     # левая колонка: слои сервиса
    M, MW = 3.65, 1.95                      # средняя колонка: модуль отчётов
    Rx, RW = 6.05, 1.55                     # правая колонка: модули платформы
    rows = {1: (6.85, 1.1), 2: (5.5, 0.85), 3: (4.2, 0.85), 4: (3.0, 0.75), 5: (1.85, 0.7)}
    top = 8.75                              # верх рамки сервиса

    # клиент и внешние интерфейсы
    client_x = 4.6
    actor_bottom = actor(ax, client_x, H - 0.15, 'Клиент', fs=10)
    text(ax, client_x, actor_bottom - 0.04, 'браузер (Swagger UI) или другая система', fs=8.5, color=GRAY)
    api_y = top + 0.3
    x_rest, x_rep, x_doc = L + LW_ - 0.25, M + MW - 0.15, Rx + RW / 2
    for cx in (x_rest, x_rep, x_doc):
        lollipop(ax, cx, api_y)
        dependency(ax, [(client_x, actor_bottom - 0.2), (cx, api_y + R + 0.01)])
    text(ax, x_rest - 0.15, api_y + 0.09, 'REST API /api/v1/**', fs=8.5, ha='right', color=DARK)
    text(ax, x_rest - 0.15, api_y - 0.09, '(HTTP, JSON)', fs=8.5, ha='right', color=DARK)
    text(ax, x_rep - 0.15, api_y - 0.2, 'отчёт по сеансу (DOCX)', fs=8.5, ha='right', color=DARK)
    for i, s in enumerate(['OpenAPI:', '/v3/api-docs,', 'Swagger UI']):
        text(ax, x_doc + 0.15, api_y + 0.18 - i * 0.18, s, fs=8.5, ha='left', color=DARK)

    # сам сервис
    ax.add_patch(Rectangle((0.25, 1.6), W - 0.5, top - 1.6, fc='none', ec=DARK, lw=1.4, zorder=1))
    text(ax, 0.4, top - 0.15, '«component»', fs=8.5, ha='left', color=GRAY)
    text(ax, 0.4, top - 0.33, 'Сервис мониторинга эмоций', fs=9.5, ha='left', weight='bold', color=DARK)
    text(ax, 0.4, top - 0.51, 'ems-1.0.0.jar', fs=8.5, ha='left', color=GRAY)
    y1, h1 = rows[1]
    y3, h3 = rows[3]
    package(ax, M - 0.1, y3 - 0.15, MW + 0.2, y1 + h1 - y3 + 0.3, 'report — модуль отчётов')

    component(ax, L, y1, LW_, h1, 'REST-контроллеры',
              ['SubjectController, DeviceController,', 'SessionController, RecordingController,',
               'EmotionRecordController, EmotionTypeController,', 'ApiExceptionHandler'])
    component(ax, M, y1, MW, h1 - 0.15, 'SessionReport\nController')
    component(ax, Rx, y1, RW, h1, 'springdoc-openapi', ['описание API', 'по аннотациям', 'контроллеров'])
    y2, h2 = rows[2]
    component(ax, L, y2, LW_, h2, 'Сервисы', ['SubjectService, DeviceService, SessionService,',
                                              'RecordingService, EmotionRecordService, …'])
    component(ax, M, y2, MW, h2, 'SessionReport\nService')
    component(ax, Rx, y2, RW, h2, 'JMIX Reports', ['ReportRunner,', 'движок YARG'])
    component(ax, L, y3, 1.45, h3, 'Мапперы', ['MapStruct'])
    component(ax, M, y3, MW, h3, 'SessionReport', ['SessionReportCalculator'])
    component(ax, Rx, y3, RW, h3, 'JMIX Security', ['роли и', 'пользователи'])
    y4, h4 = rows[4]
    component(ax, L, y4, LW_, h4, 'DAO', ['CrudDao, JmixCrudDao, SubjectDao, …'])
    component(ax, M, y4, MW, h4, 'config', ['SecurityConfig, OpenApiConfig,', 'ClockConfig'])
    component(ax, Rx, y4, RW, h4, 'Liquibase', ['миграции схемы'])
    y5, h5 = rows[5]
    component(ax, L, y5, M + MW - L, h5, 'JMIX Data', ['DataManager, EclipseLink (JPA)'])

    # предоставляемые интерфейсы (линия + кружок) и их использование (пунктир со стрелкой)
    def provide(cx, cy, edge_y):
        polyline(ax, [(cx, edge_y), (cx, cy - R if edge_y < cy else cy + R)])

    provide(x_rest, api_y, y1 + h1)
    provide(x_rep, api_y, y1 + h1 - 0.15)
    provide(x_doc, api_y, y1 + h1)

    xs = L + 0.75                                  # API сервисов
    cy = y2 + h2 + 0.25
    lollipop(ax, xs, cy, 'API сервисов')
    provide(xs, cy, y2 + h2)
    dependency(ax, [(xs, y1), (xs, cy + R)])

    xm = L + 0.72                                  # интерфейсы мапперов
    cy = y3 + h3 + 0.22
    lollipop(ax, xm, cy)
    text(ax, xm + R + 0.07, cy + 0.09, 'интерфейсы', fs=8.5, ha='left', color=DARK)
    text(ax, xm + R + 0.07, cy - 0.09, 'мапперов', fs=8.5, ha='left', color=DARK)
    provide(xm, cy, y3 + h3)
    dependency(ax, [(xm, y2), (xm, cy + R)])

    xd = L + 2.25                                  # CrudDao
    cy = y4 + h4 + 0.28
    lollipop(ax, xd, cy, 'CrudDao<E, K>', side='left')
    provide(xd, cy, y4 + h4)
    dependency(ax, [(xd, y2), (xd, cy + R)])
    dependency(ax, [(M, y3 + 0.3), (xd + R * 0.75, cy + R * 0.66)])

    xdm = L + 1.45                                 # DataManager
    cy = y5 + h5 + 0.2
    lollipop(ax, xdm, cy, 'DataManager')
    provide(xdm, cy, y5 + h5)
    dependency(ax, [(xdm, y4), (xdm, cy + R)])

    xr = (M + MW + Rx) / 2                         # ReportRunner
    cy = y2 + h2 - 0.2
    lollipop(ax, xr, cy)
    text(ax, xr, y2 + h2 + 0.15, 'ReportRunner', fs=8.5, color=DARK, bbox=dict(fc='white', ec='none', pad=0.5))
    polyline(ax, [(Rx, cy), (xr + R, cy)])
    dependency(ax, [(M + MW, cy), (xr - R, cy)])

    dependency(ax, [(M + MW / 2, y1), (M + MW / 2, y2 + h2)])          # контроллер отчёта -> сервис отчёта
    dependency(ax, [(Rx + 0.3, y2), (M + MW, y3 + h3 - 0.25)])         # модуль отчётов вызывает делегаты
    text(ax, Rx + 0.06, y3 + h3 + 0.2, 'делегаты', fs=8, ha='left', color=GRAY)
    dependency(ax, [(Rx + RW / 2 + 0.25, y2), (Rx + RW / 2 + 0.25, y3 + h3)])   # Reports -> Security

    # СУБД и JDBC
    jx, jy = 3.0, 1.22
    lollipop(ax, jx, jy, 'JDBC', side='left')
    polyline(ax, [(jx, jy - R), (jx, 0.95)])
    database(ax, 1.9, 0.12, 2.2, 0.85, ['СУБД', 'HSQLDB / PostgreSQL'])
    dependency(ax, [(jx, y5), (jx, jy + R)])
    dependency(ax, [(Rx + RW / 2, y4), (Rx + RW / 2, jy), (jx + R, jy)])

    save(fig, 'component_diagram.png')


# ---------------------------------------------------------------- диаграмма размещения
def node3d(ax, x, y, w, h, title, stereo='device', d=0.16, fs=10):
    ax.add_patch(Polygon([(x, y + h), (x + d, y + h + d), (x + w + d, y + h + d), (x + w, y + h)],
                         closed=True, fc=LIGHT, ec=DARK, lw=1.2, zorder=1))
    ax.add_patch(Polygon([(x + w, y), (x + w + d, y + d), (x + w + d, y + h + d), (x + w, y + h)],
                         closed=True, fc=LIGHT, ec=DARK, lw=1.2, zorder=1))
    ax.add_patch(Rectangle((x, y), w, h, fc='white', ec=DARK, lw=1.2, zorder=1))
    text(ax, x + 0.12, y + h - 0.16, '«%s»' % stereo, fs=fs - 1.5, ha='left', color=GRAY)
    text(ax, x + 0.12, y + h - 0.37, title, fs=fs, ha='left', weight='bold', color=DARK)


def environment(ax, x, y, w, h, title, fs=9.5):
    ax.add_patch(Rectangle((x, y), w, h, fc=PALE, ec=DARK, lw=1.0, zorder=2))
    text(ax, x + 0.12, y + h - 0.15, '«executionEnvironment»', fs=fs - 1.5, ha='left', color=GRAY)
    text(ax, x + 0.12, y + h - 0.35, title, fs=fs, ha='left', weight='bold', color=DARK)


def artifact(ax, x, y, w, h, name, lines=(), fs=9.5):
    ax.add_patch(Rectangle((x, y), w, h, fc='white', ec=DARK, lw=1.1, zorder=3))
    ix, iy, iw, ih, f = x + w - 0.28, y + h - 0.3, 0.16, 0.2, 0.06       # значок документа
    ax.add_patch(Polygon([(ix, iy), (ix + iw, iy), (ix + iw, iy + ih - f), (ix + iw - f, iy + ih), (ix, iy + ih)],
                         closed=True, fc='white', ec=DARK, lw=0.9, zorder=4))
    ax.add_line(Line2D([ix + iw - f, ix + iw - f, ix + iw], [iy + ih, iy + ih - f, iy + ih - f],
                       color=DARK, lw=0.9, zorder=5))
    text(ax, x + 0.12, y + h - 0.15, '«artifact»', fs=fs - 1.5, ha='left', color=GRAY)
    text(ax, x + 0.12, y + h - 0.35, name, fs=fs, ha='left', weight='bold', color=DARK)
    for i, s in enumerate(lines):
        text(ax, x + 0.12, y + h - 0.56 - i * 0.18, s, fs=fs - 1, ha='left', color=GRAY)


def deployment_diagram():
    W, H = 9.2, 6.85
    fig, ax = canvas(W, H)

    # компьютер пользователя
    node3d(ax, 0.25, 3.65, 2.6, 2.45, 'Компьютер пользователя')
    environment(ax, 0.4, 3.8, 2.3, 1.6, 'Веб-браузер')
    text(ax, 0.52, 4.75, 'Swagger UI', fs=9, ha='left', weight='bold', color=DARK)
    text(ax, 0.52, 4.53, 'или другая система —', fs=8.5, ha='left', color=GRAY)
    text(ax, 0.52, 4.35, 'HTTP-клиент', fs=8.5, ha='left', color=GRAY)

    # сервер приложений
    node3d(ax, 3.95, 2.9, 5.0, 3.6, 'Сервер приложений')
    environment(ax, 4.1, 3.05, 4.7, 2.85, 'JVM, Java 21')
    artifact(ax, 4.25, 4.1, 4.4, 1.3, 'ems-1.0.0.jar',
             ['Spring Boot 3.5, встроенный Tomcat, порт 8080;',
              'контроллеры, сервисы, мапперы, DAO, модуль',
              'отчётов; шаблон отчёта, миграции Liquibase'])
    artifact(ax, 4.25, 3.17, 4.4, 0.8, 'HSQLDB, файлы .jmix/hsqldb', ['встроенная СУБД — режим разработки'])

    # сервер БД
    node3d(ax, 3.95, 0.2, 5.0, 2.05, 'Сервер БД — режим эксплуатации')
    environment(ax, 4.1, 0.32, 4.7, 1.3, 'СУБД PostgreSQL')
    artifact(ax, 4.25, 0.42, 4.4, 0.72, 'БД ems', ['6 таблиц схемы из ЛР2'], fs=9)

    # пути связи
    y = 4.9
    polyline(ax, [(3.01, y), (3.95, y)], lw=1.3)
    text(ax, 3.48, y + 0.14, '«HTTP»', fs=9, color=DARK)
    text(ax, 3.48, y - 0.16, 'JSON, DOCX', fs=8.5, color=GRAY)
    text(ax, 3.48, y - 0.34, ':8080', fs=8.5, color=GRAY)
    x = 6.45
    polyline(ax, [(x, 2.9), (x, 2.41)], lw=1.3)
    text(ax, x + 0.1, 2.65, '«JDBC» :5432', fs=9, ha='left', color=DARK)

    note(ax, 0.25, 0.55, 3.3, 1.25,
         ['При разработке СУБД HSQLDB', 'встроена в JVM сервиса, сервер БД', 'не нужен. В эксплуатации БД',
          'переносится в PostgreSQL на', 'отдельном сервере.'], fs=8.5)
    polyline(ax, [(3.55, 1.15), (3.95, 1.15)], dashed=True, lw=0.9)

    save(fig, 'deployment_diagram.png')


if __name__ == '__main__':
    class_diagram()
    sequence_diagram()
    component_diagram()
    deployment_diagram()
