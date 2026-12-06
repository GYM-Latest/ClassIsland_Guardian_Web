import os
import sys

from PySide6.QtGui import QImage

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARDS_DIR = os.path.join(ROOT, "assets", "img", "cards")


def dims(name):
    img = QImage(os.path.join(CARDS_DIR, name))
    return img.width(), img.height()


names = sorted(n for n in os.listdir(CARDS_DIR) if n.endswith(".png"))
cards = []
for name in names:
    w, h = dims(name)
    if h == 75:
        cards.append((name, w, h))

columns = [cards[0:4], cards[4:8], cards[8:12], cards[12:16]]
shifts = ["0px", "64px", "-32px", "96px"]

tower = ['          <div class="tower">']
for index, column in enumerate(columns):
    tower.append('            <div class="tcol" style="--shift: %s">' % shifts[index])
    for name, w, h in column:
        tower.append(
            '              <div class="slot" style="--w: %dpx; --h: %dpx">'
            '<img class="scard" src="assets/img/cards/%s" width="%d" height="%d" alt="" />'
            "</div>" % (w, h, name, w, h)
        )
    tower.append("            </div>")
tower.append("          </div>")
tower_markup = "\n".join(tower)

hero = """    <section class="hero" id="top">
      <div class="container hero-grid">
        <div class="hero-copy">
          <h1>ClassIsland <span class="hl">Guardian</span></h1>
          <p class="lead">「功能强大的 ClassIsland 守护工具」</p>
          <p class="sub">
            监控进程、快照回滚、对抗劫持、预启动修复。<br />
            让 ClassIsland 在任何情况下都能稳定复现。
          </p>

          <div class="hero-actions" aria-label="站点入口">
            <a class="hbtn" href="https://github.com/GYM-Latest/ClassIsland_Guardian/releases/latest" target="_blank" rel="noopener">
              <strong>立即下载 v0.5.0</strong>
              <svg class="hbtn-arrow arrow-right" viewBox="0 0 12 20" aria-hidden="true"><path d="M2 2l8 8-8 8"/></svg>
            </a>
            <a class="hbtn" href="https://github.com/GYM-Latest/ClassIsland_Guardian" target="_blank" rel="noopener">
              <strong>GitHub 仓库</strong>
              <svg class="hbtn-arrow arrow-up-right" viewBox="0 0 12 20" aria-hidden="true"><path d="M2 2l8 8-8 8"/></svg>
            </a>
            <a class="hbtn" href="#features">
              <strong>了解更多</strong>
              <svg class="hbtn-arrow arrow-down" viewBox="0 0 12 20" aria-hidden="true"><path d="M2 2l8 8-8 8"/></svg>
            </a>
          </div>
        </div>

        <div class="hero-stage" aria-hidden="true">
%s
        </div>
      </div>
    </section>""" % tower_markup

path = os.path.join(ROOT, "index.html")
with open(path, encoding="utf-8") as f:
    html = f.read()

start = html.index('    <section class="hero" id="top">')
end = html.index("</section>", start) + len("</section>")
html = html[:start] + hero + html[end:]

with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

print("columns:", [len(c) for c in columns])
