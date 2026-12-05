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

- **深色优先**，右上角可切换浅色主题，偏好保存在 `localStorage`。
- 首屏右侧的倾斜瀑布流来自手稿：三列不规则卡片，轻微旋转（手稿标注 30°，实际取 6° 保证可读性），鼠标移动时带轻微视差。
- 所有图标为内联 SVG 精灵（`index.html` 顶部 `<symbol>`），不依赖任何图标库或 CDN。
- 支持 `prefers-reduced-motion`，关闭动画后内容仍完整可见。
- 响应式断点：1080px（单列）、760px（移动导航收起）、460px（卡片单列）。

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
