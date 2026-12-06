import sys

from PySide6.QtCore import Property, QObject, Slot
from PySide6.QtWidgets import QApplication

from RinUI import RinUIWindow


class StubBackend(QObject):
    def __init__(self):
        super().__init__()
        self._config = {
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
        self._meta = {"version": "v0.5.0", "run_hours": 128.0}
        self._state = {
            "snapshot_state": "idle",
            "snapshot_create_total": 0,
            "snapshot_create_current": 0,
            "update_status": "idle",
            "update_total": 0,
            "update_downloaded": 0,
            "latest_release": "",
        }
        self._path = {
            "classisland_path": "D:/ClassIsland",
            "classisland_process_name": "ClassIsland.Desktop.exe",
        }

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


qml_path = sys.argv[1]
out_path = sys.argv[2]
cig_base = sys.argv[3] if len(sys.argv) > 3 else ""
page_index = int(sys.argv[4]) if len(sys.argv) > 4 else 0
page_path = sys.argv[5] if len(sys.argv) > 5 else "/pages/app_settings.qml"

app = QApplication(sys.argv[:1])
win = RinUIWindow(shared_engine=False)
backend = StubBackend()
win.engine.rootContext().setContextProperty("backend", backend)
win.engine.rootContext().setContextProperty("cigBase", cig_base)
win.engine.rootContext().setContextProperty("pagePath", page_path)
win.load(qml_path)
target = win.windows[0] if win.windows else win.root_window
print("target:", type(target).__name__, flush=True)

try:
    target.setProperty("currentPage", page_index)
except Exception as exc:
    print("set page failed:", exc, flush=True)


def shoot():
    try:
        img = target.grabWindow()
        img.save(out_path)
        print("saved", out_path, img.width(), img.height(), flush=True)
    finally:
        app.quit()


from PySide6.QtCore import QTimer

QTimer.singleShot(2500, shoot)
QTimer.singleShot(15000, app.quit)
sys.exit(app.exec())
