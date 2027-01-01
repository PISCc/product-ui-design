# 按目标设备检查

只读交付平台。先记录窗口可用宽度、系统缩放、输入方式与测量单位。真机、仿真渲染和缩略截图分别标明。宽度相同也可能受系统栏、安全区域、折叠、横屏软键盘影响。

## Android

- 跟随项目现有组件和主题。触控区域建议至少 48 × 48 dp。[Android 无障碍指南](https://developer.android.com/guide/topics/ui/accessibility/apps) 也建议小文本至少 4.5∶1，其余较大文本 3∶1。普通字小于 18 sp、粗体小于 14 sp 按小文本。检查真实背景和按下、禁用、焦点等状态，区分建议与实际适用条件。
- 屏幕像素换算需要同次运行的逻辑密度，[dp = px × 160 / densityDpi](https://developer.android.com/training/multiscreen/screendensities)。图标小不一定难点，[Compose 可能在边界外扩展命中区](https://developer.android.com/develop/ui/compose/accessibility/api-defaults)。在相邻动作边缘分别点，核对 TalkBack 的名称、角色、状态和顺序。定位困难对比 [合并与未合并语义树](https://developer.android.com/develop/ui/compose/testing/apis)。
- 样本可选 320–360 dp 窄窗、项目常用宽度及实际支持的宽窗。[窗口大小分类](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) 以当前窗口为准。若在 600、840 dp 附近切布局，测试阈值两侧并保留选中项。不要仅以品牌划分布局。
- [Android 14 起支持最高 200% 非线性字体缩放](https://developer.android.com/about/versions/14/features)。在可控测试机上用大字号、长输入和真实输入法查遮挡与滚动。检查返回键先收键盘再返回时是否丢稿，系统状态栏、导航区和底部固定按钮是否争抢空间。

## Windows

- 按窄窗口、宽窗口和现有 DPI 档检查，必要时试 100%、125%、150% 及跨屏拖动。详情与列表并排时，保留选中、排序和焦点；窄窗回到列表时仍定位原项。
- 用 Tab、Shift+Tab、方向键、Enter、Esc 验证完整流程。Tab 在域间移动，复合控件内部按平台习惯导航。不要只靠悬浮暴露核心操作。见 [Microsoft 键盘指南](https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-interactions)。
- [Windows 触控建议](https://learn.microsoft.com/en-us/windows/apps/develop/input/guidelines-for-targeting) 以约 7.5 mm 为一般参考。40 × 40 像素的例子有特定 PPI 和缩放条件，不强加到所有鼠标工具栏。

## Web

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) 的 AA 检查分开做。[普通文本 4.5∶1、大文本 3∶1](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)，大文本为至少 18 pt 或粗体至少 14 pt，非必要装饰、禁用控件等有例外。[操作所需的图形和状态线索](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) 适用时与相邻颜色至少 3∶1。比较原始值，不可四舍五入凑过线。禁用、成功、错误、正负变化增加形状、文字或图标，[避免只靠色相](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)。
- [2.5.8 指针目标](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) 一般至少 24 × 24 CSS px。小目标先核实间距、等效入口、行内、用户代理和必要呈现例外。44 × 44 属增强级别。CSS 边界框只能筛查。
- 常规纵向页面试 [320 CSS px 等效回流](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) 与 [200% 文字缩放](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)。需二维布局的图表可有局部滚动，不能据此放过整页溢出。测试只有键盘能否使用，焦点是否可见。[焦点不被完全遮住](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) 是底线。弹窗打开后将焦点放到合适位置，关闭后合理返回，见 [APG 对话框](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)。

## 中文和混合内容

真实填入「研究楼 B2 · AIE2001」「3 月 8 日 09:05 前」「未提交」「已取消，原记录保留」和仅尾部不同的两个长标题。先修文案、列宽和换行，再考虑截断。不要把“未”、时间单位、文件后缀或相邻差异吞掉。字号变大仍允许自然换行。长段落看标点禁则和孤字，[W3C 中文排版需求](https://www.w3.org/TR/clreq/) 属工作草案，应用里按阅读效果裁量。

让输入法处于组字中，选字、连续中文标点、换行和提交分别试。不要把候选确认当成提交，真实输入法行为不能仅凭模拟键盘事件证明。
