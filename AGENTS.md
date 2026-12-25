# IGD 用户手册维护规范（AGENTS.md）

本文件记录 **InterferenceGrindingDressing-UserGuide**（干涉磨削砂轮修整软件用户手册）的专属事实来源、写作红线、配图脚本与发布前自检流程。

---

## 1. 事实来源与源码路径

- **关联软件仓库**：`c:\Users\Marco Nie\Development\WorkProgram\InterferenceGrindingDressing`
- **关键核查文件**（修改参数说明前必须以源码为准）：
  - 版本与界面文案 / 悬停提示：`resources/applicationInfo.json`、`resources/languagesDev.json`（`zh` 节）
  - 界面控件、显隐联动与双圆弧正/反算：`library/main_window.py`、`library/tooltip.py`
  - 偏心距与砂轮直径换算：`library/calc_helix.py`（`calc_gan_distance_from_wheel_diameter`）
  - 轮廓延长、滚轮补偿、法向直出与转子模式：`library/curve_to_wheel_points.py`、`library/main_cycle.py`
  - 侧边修正、齿根倒圆与圆弧拟合：`library/calc_flank.py`、`library/calc_geometry.py`、`library/calc_arcs.py`
  - 参数化建模与 DXF 输出：`library/draw_shape.py`

---

## 2. 坐标系、极性与核心规则（严禁写反）

1. **常规齿槽 / 砂轮画布方向**：拱顶朝上（`+Y`）；**`右侧` 对应 `X < 0`**，**`左侧` 对应 `X ≥ 0`**。
2. **DXF 截面坐标系**：
   - `法向` / `轴向`：`Y = 0` 为工件中径（分度圆），`X = 0` 为槽中心；`内螺纹` 滚道在 `Y ≥ 0`，`外螺纹` 滚道在 `Y ≤ 0`。
   - `端面(左)`（如螺杆转子 / 齿轮 / 蜗杆）：**以工件轴心 `(0, 0)` 为原点，不叠加 `±d₂/2` 偏移**（切勿指导用户平移到中径）。
3. **双圆弧建模规则**：
   - 正算公式：`R = (Dw/2) * k`，`dx = (R - Dw/2) * sin(α)`，`dy = (R - Dw/2) * cos(α)`。
   - 中部蓝灰框（`#78a6bc`）的水平与垂直偏移**均填正数**，程序自动按左右侧赋正负号。
   - 第 2 项直径标签受 `基本参数 -> 工件类型` 联动：**`内螺纹` 显示 `工件小径`**，**`外螺纹` 显示 `工件大径`**；截断高度为两直径差的一半。
4. **渐开线齿轮 vs 花键**：
   - `花键` 模式按 DIN 5480 压力角（`30° / 37.5° / 45°`）自动定齿高并隐藏 `齿高调节`。
   - 非标压力角（如 `23.5°`）且需指定 `da / df` 时，选 `齿轮` + `齿高模式 = 设置直径`。
5. **侧边修正与转子开关**：
   - 开启 `轮廓x0法向匹配齿型x0 = 是`（转子）时，自动跳过 `侧边修正`。
   - 开启 `法向作为砂轮廓形 = 是` 生效的前提：**必须同时在 `基本参数` 页勾选标准螺旋升角复选框**。
6. **三大工况建议步距与偏心距关系**：
   - `砂轮直径间隔` 建议值：**内螺纹 `0.05 ~ 0.2 mm`**，**外螺纹 `10 ~ 50 mm`**。
   - 最大与最小实际偏心距相等时，`间隔变化` 按钮自动置灰禁用。
   - `误差对比` 默认 `最大误差距离` 为 **`0.5 mm`**；`DXF 文件对比` 需选满 3 个文件；`DXF 变换` 顺序固定为 **`缩放 → 旋转 → 平移`**。

---

## 3. 内容写作与保密红线

- **条理清晰**：每个参数使用精炼表格（≤ 5 列）或分层短条目（含义与单位 / 不同工况如何设置 / 联动与影响 / 注意事项），避免大段长文本。
- **程序模式去内部化**：面向用户的手册中**禁止暴露** `mode_common`、`ui_config`、`program_mode_config`、五级配置优先级、定制模式编号清单（`模式-0` ~ `模式-100`）或机床内部寄存器细节，统一用面向现场操作员的自然语言说明。
- **Markdown 表格转义**：表格单元格内**严禁出现未转义的竖线 `|`**（包括反引号代码 `` `|a - b|` `` 内），绝对值请改写为括号或 HTML 实体 `&#124;`。
- **样式约定**：[styles/website.css](styles/website.css) 中首列 `min-width` 保持 `72px`（勿放大至 `96px+`），避免 `660px` 窄屏溢出；普通表格单元格使用 `overflow-wrap: break-word; word-break: normal;`（仅 `code` 单元格断词），防止“单位 / mm”等短列竖排拆字。
- **标题排版约定**：章节标题（`#` ~ `######`）中**不对普通中文参数名或界面名称加反引号**，仅对真实后缀/路径/型号代号（如 `.SPF`、`~/.igd`、`BNS-2020-R`）使用；CSS 中 `h1..h6 code` 保持 `font-size: 0.9em` 跟随标题字号粗细。

---

## 4. 配图与实机截图脚本用法

- **参数示意图脚本**：`python tools/rebuild_param_diagrams.py`
  - 维护并生成 7 张核心原理图（含 `param_dxf_coord_and_info_flow.png`、`tool_dxf_sort_and_transform.png` 等）。
  - 注意：`Microsoft YaHei` 缺少 Unicode 下标 `₀₁₂₃₄`，请统一使用 matplotlib mathtext（如 `$d_2$`、`$D_0$`）。
- **封面图更新**：仅调用 `build_images.build_covers()`（切勿整跑 `tools/build_images.py`，以免覆盖已修正的高清参数图！），更新后同步至根目录 `cover.jpg` 与 `cover_small.jpg`。
- **实机 UI 截图重拍**（使用软件仓库 `.venv`）：
  1. `..\InterferenceGrindingDressing\.venv\Scripts\python.exe tools\capture_v324_screenshots.py --prep`
  2. `... --prep-rollpath`
  3. `... --login`
  4. `... --main`
  5. `... --cleanup`（必须执行，清理临时目录 `D:\IGD_Workspace`）
- **截图后同步**：若版本或结果数值变更，需同步更新正文对应版本号及 [canvas_views.md](4_plots_and_outputs/canvas_views.md) 中引用的圆弧半径、直径和接触角数值。

---

## 5. 发布与推送前强制自检流程

1. **静态审计**：确认 `SUMMARY.md` 链接全有效、无孤立章节（除 `SUMMARY.md`）、无缺失图片、无旧版本号、无内部配置词、无未配对 `$`、Markdown 表格各行列数一致且无单元格内未转义 `|`。
2. **构建与 HTML 扫描**：`npx honkit build`（确认 `40 pages`，`AGENTS.md` 被 `.bookignore` 排除），扫描 `_book/**/*.html` 确认 `katex_err = 0`、表行列数错位 `0`、正文残余反引号 `` ` `` 为 `0`、未渲染 `**` 为 `0`。
3. **Playwright 4 视口检查**：在 `1366 / 1024 / 800 / 660px` 视口下遍历全部页面，确认断图 `0`、表格溢出 `0`，并对关键改动页截图目视验收。
4. **PDF 导出校验**：`npx honkit pdf . output.pdf`，确认退出码 `0`、`%PDF-` 文件头且大小正常。
5. **仓库清洁**：确认 `D:\IGD_Workspace` 不存在，`git status -s` 仅包含预期提交文件后执行 `git push`。
