# Visual Art Direction & Product UI Design

给 Codex 的两套独立设计技能，面向网页、桌面软件和移动应用。一个负责画面风格，一个负责操作体验。可以只装其中一个，也可以一起使用。

| 想解决的问题 | 选择 |
|---|---|
| 界面能用，但有模板感。想重做构图、排字、图形与配色 | [`$visual-art-direction` · 界面美术指导](skills/visual-art-direction/SKILL.md) |
| 流程不清楚、容易误操作、需要实现或测试完整界面 | [`$product-ui-design` · 产品界面设计与实测](skills/product-ui-design/SKILL.md) |

[安装方法](#install) · [可切换的视觉对照](https://piscc.github.io/product-ui-design/visual/) · [MIT](LICENSE)

## 选择风格

[打开界面风格样册](https://piscc.github.io/product-ui-design/visual/) · 切换桌面和手机预览，点击「复制使用指令」，粘贴到自己的项目对话中。每种风格有独立配方，可以指定中文名或英文代号。

| 预览 | 适合的项目 | 风格配方 |
|---|---|---|
| [自然志](https://piscc.github.io/product-ui-design/visual/#book) | 阅读器、图鉴、收藏目录 | [book](skills/visual-art-direction/styles/book.md) |
| [制图室](https://piscc.github.io/product-ui-design/visual/#scope) | 图形工具、工程、地图 | [scope](skills/visual-art-direction/styles/scope.md) |
| [丝网海报](https://piscc.github.io/product-ui-design/visual/#press) | 文化活动、独立品牌 | [press](skills/visual-art-direction/styles/press.md) |
| [国际主义网格](https://piscc.github.io/product-ui-design/visual/#swiss) | 展览、专业网站 | [swiss](skills/visual-art-direction/styles/swiss.md) |
| [趣味拼贴](https://piscc.github.io/product-ui-design/visual/#play) | 教育、活动、社群 | [play](skills/visual-art-direction/styles/play.md) |
| [纸上清单](https://piscc.github.io/product-ui-design/visual/#paperdesk) | 个人计划、写作、生活工具 | [paperdesk](skills/visual-art-direction/styles/paperdesk.md) |
| [调音台](https://piscc.github.io/product-ui-design/visual/#mixboard) | 多对象编辑、专业控制台 | [mixboard](skills/visual-art-direction/styles/mixboard.md) |

> $visual-art-direction 用纸上清单（paperdesk）的疏密和笔触改进现有应用。沿用我的品牌色和数据，用项目里的真实物件设计图标。只调整外观，保留原功能。

前三种样张使用相同的图文内容，便于比较排字、画面比例和图形处理。样张包含静态稿，配方可以迁移到其他题材。也可从用户提供的参考图出发自定义新方向。

## 界面美术指导

先看原项目和视觉参照，用真实内容比较构图，再精修字形、色彩、插图、材质和留白。希望保留功能、只改观感时可以直接说。

> $visual-art-direction 保留这个网站的内容和功能。现在每块内容都有浅色圆角底，像同一套模板。给我两种在重心、字体和留白上都不同的方向，用同一篇内容做可见小样。先别改正式页面。

> $visual-art-direction 重新设计这个桌面编辑器的视觉风格。保留快捷键、操作和数据密度。从已有素材中提取一种可重复的视觉特征，让它延续到工具栏、编辑区和选中态。直接落地，展示修改前后的截图。

**怎样形成自己的风格。** 可以附上喜欢和不喜欢的各一张图。技能会区分明确偏好与暂时推测，提取可以跨屏沿用的比例、轮廓、字形和图像关系。没有必要给所有项目套用同一种字体或配色。

[网站实图拆解](skills/visual-art-direction/references/web.md) · [软件实图拆解](skills/visual-art-direction/references/apps.md) · [教程与练习](skills/visual-art-direction/references/studio.md) · [个人风格记录](skills/visual-art-direction/references/taste.md)

## 产品界面设计与实测

从一句产品需求、已有代码、设计稿或截图开始。你可以让 Codex 规划操作流程、比较布局、实现界面，或只做评审。它会根据项目已有的组件和设计语言选择方案，按任务检查中文排版、交互状态和跨端适配。

[技能正文](skills/product-ui-design/SKILL.md) · [设计方法](skills/product-ui-design/references/visual.md) · [平台适配](skills/product-ui-design/references/platforms.md) · [验证工具](skills/product-ui-design/references/testing.md)

## 可以交给它哪些工作

| 任务 | 交付内容 |
| --- | --- |
| 规划新产品 | 关键操作流程、布局取舍、异常路径和验收示例 |
| 设计并实现界面 | 结合项目技术栈的可运行界面，包含与任务相关的加载、空结果、错误与恢复状态 |
| 改版或局部修复 | 定位问题，保留已有行为与组件，在相同条件下复测 |
| 还原设计稿 | 对齐字体、间距、素材和控件状态，按相同视口对照截图 |
| 只做评审 | 按影响排序的问题、可定位的证据、具体改法和复验步骤 |

**网页 · 从零设计**

> $product-ui-design 设计并实现一个响应式作品集网站。访客应能快速判断我做过什么、承担了哪些工作并找到项目链接。比较两种内容结构，选一个实现，用长项目名检查窄屏和桌面布局。

**桌面软件 · 改进现有界面**

> $product-ui-design 改进这个 Windows 文件管理器的搜索结果页。让用户能分清不同目录中的同名文件，保留现有快捷键。验证仅用键盘打开文件、返回列表和恢复选中项的过程。

**移动应用 · 只做评审**

> $product-ui-design 评审这组 Android 表单截图，重点找出大字号、软键盘和保存失败时可能遇到的问题。区分截图能证明的事实和需要真机验证的推测。只给改法与复测步骤，不改代码。

**设计稿 · 还原与适配**

> $product-ui-design 用已有组件还原这份设置页设计稿。先在原始窗口尺寸核对视觉差异，再检查深色模式与长中文标签。单列设计稿未覆盖的状态和处理依据。

## 一起使用

> 先用 $product-ui-design 梳理任务、界面结构和错误恢复。再用 $visual-art-direction 比较两种视觉方向，选定一版实现。用相同的内容在宽窄窗口下检查外观与操作。

<a id="install"></a>

## 安装到 Codex

从 [skills](skills) 里选一个或两个目录，**整个目录**复制到个人的 `~/.agents/skills/`，或目标项目的 `.agents/skills/`。同一技能选一个位置安装。已存在同名目录时先比较版本，避免覆盖本地修改。

```text
.agents/skills/
├── visual-art-direction/
│   ├── SKILL.md
│   ├── agents/
│   ├── references/
│   └── styles/
└── product-ui-design/
    ├── SKILL.md
    ├── agents/
    ├── references/
    └── scripts/
```

在 Codex 新对话中用上方名称显式调用。参见 [Codex Skills](https://learn.chatgpt.com/docs/build-skills)。

## 产品设计资料与选用工具

- [10 个产品案例](skills/product-ui-design/references/gallery.md)与[13 个用户问题](skills/product-ui-design/references/field-notes.md)保留一手出处和适用边界，按任务取用。
- [平台检查](skills/product-ui-design/references/platforms.md)覆盖中文混排、键盘、触控和缩放。[状态与恢复](skills/product-ui-design/references/flows.md)覆盖中断、输入纠正、同步和重复提交。
- [测量工具](skills/product-ui-design/references/testing.md)可按需运行。正文可独立使用。对比度和 Android XML 脚本只需 Python 3.9+，离线网页检查另需 Python Playwright 和 Chromium。仅对可信页面运行。
- 仓库根目录运行 `python -B tests/test_tools.py`。需安装 Python Playwright 和配套 Chromium，使用本机 Edge 时设置环境变量 `LAB_BROWSER=msedge`。测试使用合成样本。

检查脚本提供待复核的线索。截图无法单独证明键盘、读屏或后台任务正常运行。可查看[一个完整的设计与验证案例](example/README.md)。

## License

[MIT](LICENSE) · PISCc。外链指向的第三方材料仍归各自权利人所有。
