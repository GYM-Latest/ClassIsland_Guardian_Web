> 本仓库完全使用 Vibecoding 编写，未经人工彻底审查，请谅解。

# ClassIsland Guardian · 官网

[ClassIsland Guardian](https://github.com/GYM-Latest/ClassIsland_Guardian) 的项目主页，静态站点，零依赖、零构建，面向桌面浏览器。

> ⌜念念不忘，必有回响⌟

![官网预览](docs/preview.png)

## 本地预览

直接双击 `index.html`，或用任意静态服务器：

```bash
python -m http.server 8000
```

## 目录结构

```
.
├── index.html
├── assets/
│   ├── css/style.css
│   ├── js/main.js
│   └── img/
│       ├── logo.svg
│       ├── ui-preview.png
│       └── cards/            # 从真实 QML 页面裁出的 SettingCard 截图
├── tools/qml-preview/
│   ├── render.py             # 渲染整页截图
│   ├── window.qml            # 应用窗口外壳 + Loader
│   ├── render.py             # 渲染真实页面截图
│   ├── crop_cards.py         # 从真实页面裁出 SettingCard
│   └── gen_hero.py           # 生成首屏瀑布流 HTML
├── docs/preview.png
├── LICENSE
└── README.md
```

## 部署

### GitHub Pages

仓库自带 .github/workflows/pages.yml：推送到 master 后自动构建，只发布 index.html 和 ssets/（约 480 KB），其它目录（	ools/、docs/）不会上线。

1. 推送仓库：
   `ash
   git remote add origin https://github.com/GYM-Latest/ClassIsland_Guardian_Web.git
   git push -u origin master
   `
2. 仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**；
3. 等第一次 workflow 跑完，站点地址为 https://<用户名>.github.io/ClassIsland_Guardian_Web/。

页面里的资源全部是相对路径，直接放在 Pages 的项目子路径下也能正常加载（已在 /ClassIsland_Guardian_Web/ 子路径下验证）。

### 热铁盒

把 dist/（或 ClassIsland_Guardian_Web.zip）上传即可，保持 index.html 在根、ssets/ 目录结构不变。

## 设计

- 单一深色主题，配色贴近 ClassIsland 的 SettingCard（`#1b1b1b` 背景 / `#2b2b2b` 卡片 / `#4cc2ff` 强调色）。
- 无顶栏，页面直接从标题开始；导航链接放在页脚。
- 首屏占满一屏（`100vh`）：标题在左上；三个入口按钮在左下角，左侧贴齐视口左边缘、底边与视口底边接轨。
- 三个按钮相互独立、间距 10px，每个都有右侧斜切（切角 = 高度 × `tan(30°)`）；三块依次右移 `间距 × tan(30°)`，让斜边落在同一条直线上——视觉上是一条时连时断的斜线。下载按钮用强调色高亮，按钮上只有主标题、没有灰色副标题。
- 首屏右侧瀑布流：真实 QML 页面按 900px 逻辑宽、2 倍像素密度渲染（保证截图清晰），裁出统一高 75px 的 SettingCard，再裁掉卡片中部空白、在文字与控件之间保留 36px 间距；每张顺时针旋转 90° 变成竖向长条，4 列竖排，整组逆时针倾斜 30° 并随视口放大（1.26~1.72 倍）——单条约一屏长，第四列绝大部分在屏幕外。
- 字体优先使用 `HarmonyOS Sans SC`，回退到 Segoe UI Variable / Noto Sans SC。
- 仅适配桌面宽度（`body` 最小宽度 1280px），不做移动端布局。
- 支持 `prefers-reduced-motion`；`?reveal-all` 用于截图时展开全部滚动动画元素。

## 重新生成截图

需要主仓库与 RinUI 运行环境（`E:\SXSJ Software\ClassIsland_Guardian`）。

整页预览：

```bash
python tools/qml-preview/render.py \
  tools/qml-preview/window.qml \
  assets/img/ui-preview.png \
  "file:///E:/SXSJ%20Software/ClassIsland_Guardian/src/ui"
```

裁出 SettingCard（对每个页面执行一次，输出到临时目录）：

```bash
python tools/qml-preview/crop_cards.py \
  "file:///E:/SXSJ%20Software/ClassIsland_Guardian/src/ui/pages/app_settings.qml" \
  "%TEMP%/cards_app_settings" 520 1700
```

把选中的截图复制到 `assets/img/cards/` 后，重新生成首屏瀑布流：

```bash
python tools/qml-preview/gen_hero.py
```

`gen_hero.py` 会读取 `assets/img/cards/` 中每张图的真实尺寸，改写 `index.html` 里的首屏区块。

## 部署

纯静态文件，支持 GitHub Pages / Cloudflare Pages / Vercel：构建命令留空，输出目录填 `/`。

## 许可

[GPL-3.0](LICENSE)。ClassIsland 相关商标与素材归其原作者所有，本项目非 ClassIsland 官方项目。
