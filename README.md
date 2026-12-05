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
│       └── ui-preview.png
├── tools/qml-preview/
│   ├── render.py
│   └── window.qml
├── docs/preview.png
├── LICENSE
└── README.md
```

## 设计

- 单一深色主题，配色贴近 ClassIsland 的 SettingCard（`#1b1b1b` 背景 / `#262626` 面板 / `#4cc2ff` 强调色）。
- 无顶栏，页面直接从标题开始；导航链接放在页脚。
- 首屏右侧瀑布流：每张 SettingCard 顺时针旋转 90° 变成竖向卡片，竖着排成一列；共 4 列，整组再逆时针倾斜 30°，溢出视口边缘。
- 首屏入口是一个带外框的列表：三行共享左边框与分隔线，右侧是一条贯通整个面板的斜切边（切角宽度 = 面板高度 × `tan(30°)`，与瀑布流列方向平行），行越高越靠右；箭头为无尾线单角折线，贴着斜边排布。
- 界面预览使用真实的 QML 离屏渲染截图，不是手绘示意图。
- 仅适配桌面宽度（`body` 最小宽度 1280px），不做移动端布局。
- 支持 `prefers-reduced-motion`；`?reveal-all` 用于截图时展开全部滚动动画元素。

## 重新生成界面截图

需要主仓库与 RinUI 运行环境：

```bash
python tools/qml-preview/render.py \
  tools/qml-preview/window.qml \
  assets/img/ui-preview.png \
  "file:///E:/SXSJ%20Software/ClassIsland_Guardian/src/ui"
```

脚本用 `RinUIWindow` 加载窗口，`window.qml` 通过 `Loader` 加载主仓库真实页面，`StubBackend` 提供页面所需的 `backend` 上下文属性，最后 `grabWindow()` 导出 PNG。

## 部署

纯静态文件，支持 GitHub Pages / Cloudflare Pages / Vercel：构建命令留空，输出目录填 `/`。

## 许可

[GPL-3.0](LICENSE)。ClassIsland 相关商标与素材归其原作者所有，本项目非 ClassIsland 官方项目。
