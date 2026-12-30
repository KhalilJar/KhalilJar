<div align="center">

<picture>
  <source media="(max-width: 640px)" srcset="assets/banner-mobile.svg">
  <img src="assets/banner.svg" alt="KhalilJar — 把想法锻造成顺手的工具。DSH 插件作者、开源工具作者、非科班自学者" width="100%">
</picture>

<br>

**我是 Jay Jar（KhalilJar）——学的是环境工程，爱上的是写代码。**  
没上过科班课程，就自己啃源码、翻文档；遇到卡住自己的问题，就顺手把它做成工具。  
如果恰好也帮到了你，那这件事就更有意思了。

<sub>📍 湖南科技大学 · 环境工程 · 2027 届 &nbsp;|&nbsp; 💬 聊 DSH 插件、开源工具、桌面体验</sub>

</div>

---

## 💙 我的贡献，每天都在被一条蛇吃掉

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KhalilJar/KhalilJar/output/snake-dark.svg?v=rem-blue-20261230">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/KhalilJar/KhalilJar/output/snake-light.svg?v=rem-blue-20261230">
    <img src="https://raw.githubusercontent.com/KhalilJar/KhalilJar/output/snake-light.svg?v=rem-blue-20261230" alt="KhalilJar 的 GitHub 贡献贪吃蛇：小蛇沿着贡献格吃掉每一天的提交" width="100%">
  </picture>
</p>

<p align="center"><sub>每一格都是一次提交。这条蛇由 GitHub Actions 每天自动放出来跑一圈，亮 / 暗主题自动切换，颜色是蕾姆的天蓝。</sub></p>

## 📊 数字里的 KhalilJar

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/stats-mobile.svg">
    <img src="assets/stats.svg" alt="KhalilJar 的 GitHub 数据面板：公开仓库、原创仓库、已发布包、已合并 PR、评审中 PR、公开提交" width="100%">
  </picture>
</p>

<p align="center"><sub>公开仓库 / 原创仓库 / 已发布包（npm ×2 + PyPI ×1）/ 已合并 PR / 评审中 PR / 公开提交 —— 数据每天自动刷新。</sub></p>

## 🛠 精选作品

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/work-stack.svg">
    <img src="assets/work-grid.svg" alt="KhalilJar 的六件精选作品：dsh-TermsTree、cadgb、Remu Desktop Shortcuts、BookkeepingApp、kana-desktop-devtools、supreme-parakeet" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/KhalilJar/DSH-TermsTree"><b>dsh-TermsTree</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/KhalilJar/cadgb"><b>cadgb</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/KhalilJar/Remu-desktop-shortcuts"><b>Remu Desktop Shortcuts</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/KhalilJar/jishibenapp"><b>BookkeepingApp</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/KhalilJar/kana-desktop-devtools"><b>kana-desktop-devtools</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/KhalilJar/supreme-parakeet"><b>supreme-parakeet</b></a>
</p>

### 01 · [dsh-TermsTree](https://github.com/KhalilJar/DSH-TermsTree) — 术语知识树

AI 每轮回答都冒出几个新名词，回头全忘了谁挂在谁下面。**dsh-TermsTree** 把它们从回复里「摘」下来，按父子关系攒成一颗知识树。

- **四种入口收词**：回复操作栏 `✎`、输入框旁的 `🌿`、右栏标签页、聊天选区悬浮条；在回复正文里拖选，停稳就暂存到待收区。
- **真的树，不是列表**：真实根节点 + 显式父节点；圆形树图支持横向 / 纵向布局、搜索、状态筛选，三态（草稿 / 学习中 / 已掌握）加「我的理解」笔记。
- **来源可追溯，数据在自己手里**：每个术语都能挂回来源会话和原文；存在工作区的 `.dsh/terms/terms.json`，可随项目提交进 Git；带版本号冲突检测与文件锁，不会悄悄覆盖。
- 📦 [`dsh-termstree@1.1.0`](https://www.npmjs.com/package/dsh-termstree) · [Releases](https://github.com/KhalilJar/DSH-TermsTree/releases)

### 02 · [cadgb](https://github.com/KhalilJar/cadgb) — 中文工程制图样板库

给 `ezdxf` 补上中国制图规范的那一层：把每次画图都要重抄的图框、标题栏、配色、线宽和符号，打包成一套顺手的 API。

- **A0–A4 图框 + GB/T 10609.1 风格标题栏**；14 层 ACI 配色与线宽、真正的 `DIMENSION` 标注、GB/T 50001 标高符号、指北针与图例。
- **自带 lint 自检**：抓用线 + 文字摆出来的「假标注」、同类色、SHX 字体吃中文、`?` 文字 —— 交图前先把错误挑出来。
- 下面那张污水处理站总平面图，和工艺高程图、设备结构图一起，都是用同一套代码画出来的。`pip install cadgb` · [PyPI](https://pypi.org/project/cadgb/)

<details>
<summary><b>👀 看看 cadgb 画出来的图 — 污水处理站总平面图</b></summary>
<br>
<p align="center">
  <img src="assets/cadgb-plan.png" alt="用 cadgb 生成的污水处理站总平面布置图：A2 图框、标题栏、构筑物编号、图例、指北针与真实标注一应俱全" width="100%">
</p>
</details>

### 03 · [Remu Desktop Shortcuts](https://github.com/KhalilJar/Remu-desktop-shortcuts) — 给 DSH 的快捷键增强

官方 DSH Desktop、社区版 dsh-desktop 和浏览器里的 DSH Web 都能用。最特别的是**会话轮切板**：按住 `Alt` 连按基础键，所有会话铺成矩形网格；松开 `Alt`，才切到高亮的那一个。

- 录一次 `Alt+Q` 就能派生三种手势：`Alt+Q` 正向轮切、`Shift+Alt+Q` 反向、`Ctrl+Alt+Q` 固定面板（`Enter` 或点击卡片打开）。
- 另外还有会话速切、返回上一个会话、回到输入框并聚焦、功能页 1–9、DevTools 等可录制动作；**Windows 实机验证**，不抢系统的 `Alt+Tab`。
- 📦 [`kana-desktop-shortcuts@0.4.19`](https://www.npmjs.com/package/kana-desktop-shortcuts) · [Releases](https://github.com/KhalilJar/Remu-desktop-shortcuts/releases)

### 04 · [BookkeepingApp](https://github.com/KhalilJar/jishibenapp) — 从 Android 到后端的全栈记账应用

一个从手机记账到后端存数据的完整项目；前端在 AI Agent 协作下完成，后端由我手写。

- **客户端**：Kotlin + Jetpack Compose；**服务端**：Java 17 + Spring Boot 3.5 + Spring Security + JPA + MySQL 8。
- 安全细节没省：BCrypt 加盐哈希、JWT Access + Refresh 双令牌、全局异常处理。
- 仓库包含完整的 Android 工程与服务端源码：📦 [Releases · v1.1](https://github.com/KhalilJar/jishibenapp/releases) · [源码](https://github.com/KhalilJar/jishibenapp)

### 05 · [kana-desktop-devtools](https://github.com/KhalilJar/kana-desktop-devtools) — 给 DSH Desktop 的一个小入口

DSH Desktop 增强模式下的一个小补丁：在侧边栏底部加一个「开发者工具」按钮，点一下直接切换主界面 DevTools。

- 通过 `sidebar.footer.action` 扩展点接入，点击时调用宿主的 `developer` 动作；只在需要它的增强模式下出现。
- 独立的插件 bundle，不改宿主源码，只做一件事。

### 06 · [supreme-parakeet](https://github.com/KhalilJar/supreme-parakeet) — 客户管理后台可交互原型

一份用原生 HTML / CSS / JS 写的客户管理后台。没有构建步骤，下载后直接用浏览器打开就能点：

- 列表搜索与筛选、新增 / 编辑 / 详情 / 删除二次确认，删掉的客户进回收站还能恢复。
- 「7 天内待跟进」筛选、空状态、错误提示和 Toast 都做了；只用 mock 数据驱动，但一条业务链路能完整走通。

## 🌊 上游足迹

自己的工具在发布，也在给别人的工具提改进。给上游的 **4 个 PR 已经合并**，还有 **2 个正在评审中**：

| 仓库 | 改动 | 状态 |
| --- | --- | --- |
| [awesome-dsh-plugin #13012](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/13012) | 把 Remu Desktop Shortcuts 收录进插件列表 | ✅ 已合并 |
| [awesome-dsh-plugin #14350](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/14350) | 提交 Remu Desktop Shortcuts 的插件收录配置 | ✅ 已合并 |
| [awesome-dsh-plugin #28057](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/28057) | 把 DSH-TermsTree 收录进 Tools & Capabilities | ✅ 已合并 |
| [lmc2007/TMallKey #3](https://github.com/lmc2007/TMallKey/pull/3) | 升级 LSPatch 至 v1.2-492，修复补丁版首次冷启动闪退 | ✅ 已合并 |
| [anywhere-labs/dsh-desktop #1622](https://github.com/anywhere-labs/dsh-desktop/pull/1622) | 让全局侧栏的面板条目可以按需折叠 | 🔍 评审中 |
| [spear607/playtime-windows #1](https://github.com/spear607/playtime-windows/pull/1) | 加固备份导入、启动确认与计时器关闭流程 | 🔍 评审中 |

<sub>另有 1 个自仓 PR（[DSH-TermsTree #1](https://github.com/KhalilJar/DSH-TermsTree/pull/1)）已合并：为「保存」和「已掌握」绑定快捷键，并优化操作与观感。</sub>

## 🧰 工具箱

| 语言 / 工具 | 拿它做过什么 |
| --- | --- |
| **JavaScript** | DSH 插件、桌面快捷键增强、原生交互原型；2 个 npm 包已发布 |
| **Python** | `cadgb`（基于 `ezdxf` 的中文工程制图库，已发布 PyPI）；本页的 SVG 与数据脚本 |
| **Kotlin · Java** | BookkeepingApp：Jetpack Compose 客户端 × Spring Boot 3.5 服务端 |
| **Git · GitHub Actions** | 给上游提 PR；本页的贪吃蛇与数据面板每天自动更新 |

## 🧭 关于我

- **学的是环境工程，写代码是自学的。** 湖南科技大学 2027 届；从读源码、翻官方文档开始，再靠一个个真实项目把手练熟。
- **做东西偏爱「真的会用」的切口。** 从自己每天遇到的麻烦出发：术语记不住就做知识树，图纸样板重抄就做样板库，会话太多就做轮切板。
- **把边界写清楚。** 哪些平台验证过、哪些场景不保证、为什么这样取舍，都愿意在 README 里讲明白。
- 现在最享受的事情，是早上起来看到一个自己昨天留下的想法，已经变成能装给别人用的东西。

## 📬 找到我

<p align="center">
  📮 <a href="mailto:210756659@qq.com">210756659@qq.com</a>
  &nbsp;·&nbsp; 💻 <a href="https://github.com/KhalilJar">github.com/KhalilJar</a>
  <br>
  <sub>欢迎交流 DSH 插件、开源工具、桌面体验；也欢迎靠谱的合作与机会。</sub>
</p>

---

<p align="center">
  <sub>本页的横幅、作品卡片与数据面板都由 Python 生成 SVG；贡献蛇与数据每天由 GitHub Actions 自动刷新。<br>
  © 2026 KhalilJar · 把想法锻造成顺手的工具。</sub>
</p>
