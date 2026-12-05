# ClassIsland Guardian · 官网

[ClassIsland Guardian](https://github.com/GYM-Latest/ClassIsland_Guardian) 的项目主页——静态站点，零依赖、零构建。

> ⌜念念不忘，必有回响⌟

![官网预览](docs/preview.png)

## 本地预览

直接双击 `index.html`，或用任意静态服务器：

```bash
# Python
python -m http.server 8000

# Node
npx serve .
```

然后访问 <http://localhost:8000>。

## 目录结构

```
.
├── index.html              # 单页入口
├── assets/
│   ├── css/style.css       # 全部样式（主题变量集中在文件顶部）
│   ├── js/main.js          # 主题切换、滚动显现、视差
│   └── img/
│       └── logo.svg        # 项目图标（来自 ClassIsland_Guardian）
├── LICENSE
└── README.md
```

## 设计说明

- **单一深色主题**，配色贴近 ClassIsland 的 SettingCard（`#1b1b1b` 背景 / `#2b2b2b` 卡片 / `#4cc2ff` 强调色），不做浅色主题。
- 首屏右侧的瀑布流按手稿构造：每张 SettingCard **顺时针旋转 90°** 变成竖向卡片，竖着排成一列；共 4 列，整组再**逆时针倾斜 30°**，并刻意溢出视口边缘。
- 首屏三个按钮不是圆角矩形：右侧是**斜切角**，切角宽度 = 按钮高度 × `tan(30°)`，切边与瀑布流列方向平行；按钮内嵌**无尾线、单角箭头**，方向分别为 →、↗、↓。
- 所有图标为内联 SVG 精灵（`index.html` 顶部 `<symbol>`），不依赖任何图标库或 CDN。
- 支持 `prefers-reduced-motion`；`?reveal-all` 用于截图时展开全部滚动动画元素。
- 响应式断点：1080px（首屏单列、瀑布流收进独立区域）、760px（移动导航收起）、460px（进一步缩小瀑布流与按钮）。

## 修改主题色

文件 `assets/css/style.css` 顶部：

```css
:root {
  --accent: #38bdf8;   /* 主色 */
  --accent-2: #6366f1; /* 渐变副色 */
}
```

浅色主题在 `[data-theme="light"]` 中单独覆盖。

## 部署

纯静态文件，支持任意静态托管：

- **GitHub Pages**：仓库 Settings → Pages → Source 选择分支根目录即可；
- **Cloudflare Pages / Vercel / Netlify**：构建命令留空，输出目录填 `/`。

## 相关链接

- 主仓库：<https://github.com/GYM-Latest/ClassIsland_Guardian>
- 下载页：<https://github.com/GYM-Latest/ClassIsland_Guardian/releases>
- 项目文档：<https://github.com/GYM-Latest/ClassIsland_Guardian/tree/dev/v0.5.0/docs>

## 许可

[GPL-3.0](LICENSE)。站点内容与 ClassIsland Guardian 项目保持一致；ClassIsland 相关商标与素材归其原作者所有，本项目非 ClassIsland 官方项目。
