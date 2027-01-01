# product-ui-design

**面向网页、桌面软件和移动应用的通用 UI/UX 设计 Skill，适用于 Codex。**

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

## 快速使用

安装后，在项目对话中输入 `$product-ui-design`，说明使用者、要完成的动作和希望交付的结果。下面的指令可以直接改用。

**网页 · 从零设计**

> $product-ui-design 设计并实现一个响应式作品集网站。访客应能快速判断我做过什么、承担了哪些工作并找到项目链接。比较两种内容结构，选一个实现，用长项目名检查窄屏和桌面布局。

**桌面软件 · 改进现有界面**

> $product-ui-design 改进这个 Windows 文件管理器的搜索结果页。让用户能分清不同目录中的同名文件，保留现有快捷键。验证仅用键盘打开文件、返回列表和恢复选中项的过程。

**移动应用 · 只做评审**

> $product-ui-design 评审这组 Android 表单截图，重点找出大字号、软键盘和保存失败时可能遇到的问题。区分截图能证明的事实和需要真机验证的推测。只给改法与复测步骤，不改代码。

**设计稿 · 还原与适配**

> $product-ui-design 用已有组件还原这份设置页设计稿。先在原始窗口尺寸核对视觉差异，再检查深色模式与长中文标签。单列设计稿未覆盖的状态和处理依据。

## 安装到 Codex

把 [skills/product-ui-design](skills/product-ui-design) 这个目录整体复制到个人的 `~/.agents/skills/`，或目标项目的 `.agents/skills/`。安装后应能看到 `.agents/skills/product-ui-design/SKILL.md`。已有同名目录请先比较版本。只在一处安装即可。

使用 Git 的用户可在项目根目录执行以下命令（Git Bash、macOS 或 Linux）。

```bash
git clone https://github.com/PISCc/product-ui-design.git
mkdir -p .agents/skills
test ! -e .agents/skills/product-ui-design && cp -R product-ui-design/skills/product-ui-design .agents/skills/
```

在 Codex 的新对话中用 `$product-ui-design` 显式调用。参见 [Codex Skills](https://learn.chatgpt.com/docs/build-skills)。

## 设计依据与测试

- [10 个产品案例](skills/product-ui-design/references/gallery.md)与[13 个用户问题](skills/product-ui-design/references/field-notes.md)保留一手出处和适用边界，按任务取用。
- [平台检查](skills/product-ui-design/references/platforms.md)覆盖中文混排、键盘、触控和缩放。[状态与恢复](skills/product-ui-design/references/flows.md)覆盖中断、输入纠正、同步和重复提交。
- [测量工具](skills/product-ui-design/references/testing.md)可按需运行。正文可独立使用。对比度和 Android XML 脚本只需 Python 3.9+，离线网页检查另需 Python Playwright 和 Chromium。仅对可信页面运行。
- 仓库根目录运行 `python -B tests/test_tools.py`。需安装 Python Playwright 和配套 Chromium，使用本机 Edge 时设置环境变量 `LAB_BROWSER=msedge`。测试使用合成样本。

检查脚本提供待复核的线索。截图无法单独证明键盘、读屏或后台任务正常运行。可查看[一个完整的设计与验证案例](example/README.md)。

## License

[MIT](LICENSE) · PISCc。外链指向的第三方材料仍归各自权利人所有。
