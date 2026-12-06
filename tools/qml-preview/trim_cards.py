import os
import sys

from PySide6.QtGui import QImage, QColor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARDS_DIR = os.path.join(ROOT, "assets", "img", "cards")
GAP = 72
THRESHOLD = 140
CORNER = 24
MERGE = 56


def content_columns(img):
    w, h = img.width(), img.height()
    cols = []
    for x in range(w):
        hit = False
        for y in range(h):
            c = img.pixelColor(x, y)
            if max(c.red(), c.green(), c.blue()) > THRESHOLD:
                hit = True
                break
        cols.append(hit)
    return cols


def groups_of(cols):
    groups = []
    start = None
    for x, flag in enumerate(cols):
        if flag and start is None:
            start = x
        elif not flag and start is not None:
            groups.append((start, x))
            start = None
    if start is not None:
        groups.append((start, len(cols)))
    merged = []
    for g in groups:
        if merged and g[0] - merged[-1][1] < MERGE:
            merged[-1] = (merged[-1][0], g[1])
        else:
            merged.append(g)
    return merged


def trim(path):
    img = QImage(path)
    w, h = img.width(), img.height()
    groups = groups_of(content_columns(img))
    if not groups:
        return None

    left_end = min(groups[0][1] + 16, w - CORNER)
    right_start = max(groups[-1][0] - 16, left_end)
    blank_x = (left_end + right_start) // 2
    blank_x = min(max(blank_x, 0), w - 1)

    left_w = left_end
    right_w = w - right_start
    new_w = left_w + GAP + right_w

    out = QImage(new_w, h, QImage.Format_ARGB32)
    out.fill(QColor(0, 0, 0, 0))

    for x in range(left_w):
        for y in range(h):
            out.setPixelColor(x, y, img.pixelColor(x, y))

    for x in range(left_w, left_w + GAP):
        for y in range(h):
            out.setPixelColor(x, y, img.pixelColor(blank_x, y))

    for x in range(right_w):
        for y in range(h):
            out.setPixelColor(left_w + GAP + x, y, img.pixelColor(right_start + x, y))

    out.save(path)
    return new_w


for name in sorted(os.listdir(CARDS_DIR)):
    if not name.endswith(".png"):
        continue
    path = os.path.join(CARDS_DIR, name)
    w, h = QImage(path).width(), QImage(path).height()
    new_w = trim(path)
    print(name, w, "->", new_w, "x", h)
