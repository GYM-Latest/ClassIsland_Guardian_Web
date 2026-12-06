import os
import sys

from PySide6.QtCore import Property, QEventLoop, QObject, QTimer, QUrl, Slot
from PySide6.QtQml import QQmlComponent
from PySide6.QtWidgets import QApplication

from RinUI import RinUIWindow
from RinUI.core.config import RINUI_PATH

PAGE_QML = """import QtQuick
import QtQuick.Layouts
import RinUI

Window {{
    id: root
    visible: false
    flags: Qt.FramelessWindowHint
    color: "#1b1b1b"
    width: {pw}
    height: {ph}

    Component.onCompleted: visible = true

    Loader {{
        width: {lw}
        height: {lh}
        scale: {scale}
        transformOrigin: Item.TopLeft
        source: "{page}"
    }}
}}
"""

STUB_CONFIG = {
    "protect_state": "running",
    "critical_process": True,
    "window_top_mode": "none",
    "auto_check_update": True,
    "update_channel": "stable",
    "notification": True,
    "tray_icon": True,
    "debug_mode": False,
    "kill_non_install_ci": False,
    "kill_multi_ci": True,
    "launch_ci_as_system": False,
    "launch_ci_as_uiaccess": True,
    "auto_restart_frozen_ci": True,
    "escape_launch_ci": True,
    "rollback_before_launch": True,
    "rollback_on_fail": True,
    "rollback_on_crash": True,
    "auto_cleanup_snapshot": True,
    "max_snapshot_count": 5,
    "cig_professional": False,
    "service_error_mode": "silent_restart",
    "task_error_mode": "silent_disable",
}

STUB_META = {"version": "v0.5.0", "run_hours": 128.0}
STUB_STATE = {
    "snapshot_state": "idle",
    "snapshot_create_total": 0,
    "snapshot_create_current": 0,
    "update_status": "idle",
    "update_total": 0,
    "update_downloaded": 0,
    "latest_release": "",
}
STUB_PATH = {
    "classisland_path": "D:/ClassIsland",
    "classisland_process_name": "ClassIsland.Desktop.exe",
}


class StubBackend(QObject):
    def __init__(self):
        super().__init__()
        self._config = dict(STUB_CONFIG)
        self._meta = dict(STUB_META)
        self._state = dict(STUB_STATE)
        self._path = dict(STUB_PATH)

    @Property("QVariantMap", constant=True)
    def config(self):
        return self._config

    @Property("QVariantMap", constant=True)
    def meta(self):
        return self._meta

    @Property("QVariantMap", constant=True)
    def state(self):
        return self._state

    @Property("QVariantMap", constant=True)
    def path(self):
        return self._path

    @Slot(str, str, "QVariant")
    def set_value(self, table, key, value):
        target = getattr(self, "_" + table, None)
        if target is not None:
            target[key] = value

    @Slot()
    def check_update(self):
        pass


page = sys.argv[1]
out_dir = sys.argv[2]
logical_w = int(sys.argv[3]) if len(sys.argv) > 3 else 900
logical_h = int(sys.argv[4]) if len(sys.argv) > 4 else 1900
scale = int(sys.argv[5]) if len(sys.argv) > 5 else 2

os.makedirs(out_dir, exist_ok=True)
tmp_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tmp_qml")
os.makedirs(tmp_dir, exist_ok=True)

app = QApplication(sys.argv[:1])
win = RinUIWindow(shared_engine=False)
engine = win.engine
engine.addImportPath(str(RINUI_PATH))
engine.rootContext().setContextProperty("ThemeManager", win.theme_manager)
backend = StubBackend()
engine.rootContext().setContextProperty("backend", backend)

qml_path = os.path.join(tmp_dir, "page.qml")
with open(qml_path, "w", encoding="utf-8") as f:
    f.write(
        PAGE_QML.format(
            pw=logical_w * scale,
            ph=logical_h * scale,
            lw=logical_w,
            lh=logical_h,
            scale=scale,
            page=page.replace("\\", "/"),
        )
    )

component = QQmlComponent(engine, QUrl.fromLocalFile(qml_path))
obj = component.create()
if obj is None:
    print("failed:", [e.toString() for e in component.errors()])
    sys.exit(1)

loop = QEventLoop()
QTimer.singleShot(1400, loop.quit)
loop.exec()

image = obj.grabWindow()
image.save(os.path.join(out_dir, "_page.png"))

from collections import Counter

counts = Counter()
w, h = image.width(), image.height()
for y in range(0, h, 3):
    for x in range(0, w, 3):
        c = image.pixelColor(x, y)
        counts[(c.red(), c.green(), c.blue())] += 1

bg = counts.most_common(1)[0][0]
card = None
for color, count in counts.most_common(12):
    if count < 50:
        continue
    if sum(color) > sum(bg) + 12:
        card = color
        break

if card is None:
    print("no card color; bg=", bg, counts.most_common(5))
    sys.exit(1)

print("bg:", bg, "card:", card)


def is_card(c):
    return (
        abs(c.red() - card[0]) <= 4
        and abs(c.green() - card[1]) <= 4
        and abs(c.blue() - card[2]) <= 4
    )


best_row = None
best_count = 0
for y in range(0, h, 4):
    count = sum(1 for x in range(0, w, 4) if is_card(image.pixelColor(x, y)))
    if count > best_count:
        best_count = count
        best_row = y

if best_row is None or best_count < 20:
    print("no card row")
    sys.exit(1)

left_guess = None
for x in range(0, w):
    if is_card(image.pixelColor(x, best_row)):
        left_guess = x
        break

if left_guess is None:
    print("no card found")
    sys.exit(1)

probe_x = left_guess + 10 * scale
flags = [is_card(image.pixelColor(probe_x, y)) for y in range(h)]

bands = []
start = None
for y, flag in enumerate(flags):
    if flag and start is None:
        start = y
    elif not flag and start is not None:
        if y - start >= 60 * scale:
            bands.append((start, y))
        start = None
if start is not None and h - start >= 60 * scale:
    bands.append((start, h))

print("bands:", [(a, b, b - a) for a, b in bands])
index = 0
for top, bottom in bands:
    left, right = w, -1
    for y in range(top, bottom, 2):
        for x in range(w):
            if is_card(image.pixelColor(x, y)):
                left = min(left, x)
                right = max(right, x)
    if right < 0:
        continue
    pad = 4 * scale
    box = (
        max(0, left - pad),
        max(0, top - pad),
        min(w, right + 1 + pad),
        min(h, bottom + 1 + pad),
    )
    crop = image.copy(box[0], box[1], box[2] - box[0], box[3] - box[1])
    name = os.path.join(out_dir, "%02d.png" % index)
    crop.save(name)
    print("saved", name, crop.width(), crop.height())
    index += 1

obj.close()
obj.deleteLater()
print("done")
