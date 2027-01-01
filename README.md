# product-ui-design

让 Codex 用真实任务设计和评审 Android、Windows 与 Web 界面。重点关注中文排版、操作反馈和失败后的恢复。

[在线体验海岸放映室](https://piscc.github.io/product-ui-design/) · [技能正文](skills/product-ui-design/SKILL.md) · [两种构图的取舍](example/decision.md) · [MIT](LICENSE)

![海岸放映室桌面版，三个场次按胶片画格并排展示](example/desktop.png)

## 三十秒试用

打开[选场示例](https://piscc.github.io/product-ui-design/)，试选 17:10 的《轮渡的最后一班》。刷新后查看「我的场次」，再换到 20:00，先保留原场，再确认改选。最后取消，刷新检查是否清空。14:30 已售罄，始终不能选择。

<p>
<img width="30%" src="example/initial.png" alt="窄屏下的三部电影和场次">
<img width="30%" src="example/confirm.png" alt="改选时核对两个场次">
<img width="30%" src="example/selected.png" alt="改选后上方显示唯一的本机场次">
</p>

数据为虚构样例，选择只留在当前浏览器，不占座、不订票。也可以下载 [docs/index.html](docs/index.html) 在本地打开，文件模式的持久化取决于浏览器设置。

## 安装到 Codex

把 [skills/product-ui-design](skills/product-ui-design) 这个目录整体复制到个人的 `~/.agents/skills/`，或目标项目的 `.agents/skills/`。安装后应能看到 `.agents/skills/product-ui-design/SKILL.md`。已有同名目录请先比较版本。只在一处安装即可。

使用 Git 的用户可在项目根目录执行以下命令（Git Bash、macOS 或 Linux）。

```bash
git clone https://github.com/PISCc/product-ui-design.git
mkdir -p .agents/skills
test ! -e .agents/skills/product-ui-design && cp -R product-ui-design/skills/product-ui-design .agents/skills/
```

在 Codex 的新对话中用 `$product-ui-design` 显式调用。参见 [Codex Skills](https://learn.chatgpt.com/docs/build-skills)。

## 用你自己的需求试一次

**新建产品**

> $product-ui-design 为校园电影展做一个中文选场网页，三场电影仅能选一场。展示余量、场地和时间。比较两种布局，用 360 和 1280 像素窗口验证长片名、改选、刷新及存储失败。交付一个可以离线打开的 HTML。

**只做评审**

> $product-ui-design 评审这组移动端截图。找出最容易导致用户误解操作结果的三处，逐条说明截图证据、改法和复验步骤。不要修改代码。

**修复已有产品**

> $product-ui-design 复现中文输入法遮挡提交按钮的问题。保留原组件和提交行为，修复后检查窄屏、大字号和输入失败，说明哪些情况尚未实测。

## 设计依据与测试

- [10 个产品案例](skills/product-ui-design/references/gallery.md)与[13 个用户问题](skills/product-ui-design/references/field-notes.md)保留一手出处和适用边界，按任务取用。
- [平台检查](skills/product-ui-design/references/platforms.md)覆盖中文混排、键盘、触控和缩放。[状态与恢复](skills/product-ui-design/references/flows.md)覆盖中断、输入纠正、同步和重复提交。
- [测量工具](skills/product-ui-design/references/testing.md)可按需运行。正文可独立使用。对比度和 Android XML 脚本只需 Python 3.9+，离线网页检查另需 Python Playwright 和 Chromium。仅对可信页面运行。
- 仓库根目录运行 `python -B tests/test_tools.py`。需安装 Python Playwright 和配套 Chromium，使用本机 Edge 时设置环境变量 `LAB_BROWSER=msedge`。测试使用合成样本。
- 示例用桌面浏览器模拟不同视口，未覆盖真机、读屏和真人试用。单次样例不能证明设计质量普遍提升。

## License

[MIT](LICENSE) · PISCc。外链指向的第三方材料仍归各自权利人所有。
