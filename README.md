# 北京邮电大学英语专业（语言学、翻译方向）学士学位论文模板（本科毕业设计模板）
> BUPT Bachelor Thesis LaTeX Template for English Majors (APA Format)

> [!NOTE]
> 同时，本仓库也保存我的学士学位论文：
> 
> **基于语义标注的英汉语序对比及自回归语言模型复现研究**
> 
> **English-Chinese Word Order Asymmetry with Semantic Annotation and Reproduction in Autoregressive Language Models**


> 马义然（Yiran Rex Ma）, 2022级人文学院英语专业（语言学与语言智能方向）

> **2026年度校优秀毕业论文（设计）**

**本项目基于[BUPTBachelorThesis](https://github.com/BYRIO/BUPTBachelorThesis)修改，满足北京邮电大学英语专业（语言学、翻译方向）本科毕业论文的格式要求。**

此处，单开一段，感谢开路先锋。

本模板在原有的中文论文模板基础上，进行了全英文格式的适配，严格参照《英语专业本科论文写作格式》和《英语专业参考文献格式》要求。（参考`english_major`路径下内容）

论文格式与内容，谨供参考。

## 具体修改细节

为了符合英语专业毕业论文的规范（全英文写作、APA 格式等），本项目进行了以下核心修改：

1.  **新建样式文件 `BUPTthesisEnglish.sty`**
    *   **字体设置**：保留了封面所需的中文支持（`ctex`），但将正文主字体统一设置为 **Times New Roman**。
    *   **章节标题格式**：
        *   一级标题（Chapter）修改为 `Chapter I`（罗马数字）形式，居中，字号三号加粗。
        *   二级标题（Section）格式修改为 `1.1`，左对齐，字号四号加粗。
        *   三级标题（Subsection）格式修改为 `1.1.1`，左对齐，字号小四号加粗。
        *   目录标题修改为 `CONTENTS`。
    *   **页眉页脚**：
        *   页眉保持中文“北京邮电大学本科毕业设计（论文）”（小五号宋体），符合学校统一规范。
        *   页脚页码改为 Times New Roman 字体。
    *   **引用格式**：引入 `biblatex` 宏包 (backend=biber)，配置参考文献为 **APA 7th** 格式，题头修改为 `References`。已配置 `uniquename=false` 以忽略同姓作者的区分（不显示首字母）。
    *   **图表标题**：
        *   图表前缀分别修改为 `Figure` 和 `Table`。
        *   图表索引编号修改为 `1-1` 形式（基于阿拉伯数字的章节号）。

2.  **重构主文件 `main.tex`**
    *   **引入新样式**：使用 `\usepackage{BUPTthesisEnglish}` 替代原有的 bachelor 样式。
    *   **文档结构调整**：
        *   **前置部分 (Front Matter)**：封面 -> 任务书 -> 成绩评定表 -> 诚信声明 -> 中英文摘要 (`abstract`) -> 目录 (`CONTENTS`)。
        *   **正文部分 (Main Matter)**：Introduction (无编号章节) -> Chapter I (正文) -> ... -> Conclusion (无编号章节)。
        *   **后置部分 (Back Matter)**：References -> Acknowledgements -> Appendix -> 外文资料 -> 开题报告等表格。

    *   **Boilerplate 保留**：严格保留了学校要求的封面、任务书、诚信声明、开题报告等 PDF 文件的引入代码，确保不违背学校的基础提交要求。

3.  **配置文件调整**
    *   `0_title_and_acknowledgements.cfg`：保留了论文题目的设置变量，你需要在此处修改你的中文题目（用于封面）和英文题目。
    *   `1_abstract.cfg`：保留了摘要的配置结构，请在此处填写中英文摘要内容。

**使用方法：**
直接编译 `main.tex` 即可。为节省编译时间，已拆分为多个文件。可在具体章节文件中局部编译，避免每次修改都编译全部内容。

推荐使用以下自动化方式：

1.  **VS Code / Cursor (推荐)**：本项目已预置 `.vscode/settings.json`，安装 **LaTeX Workshop** 插件后，会自动识别名为 `XeLaTeX -> Biber -> XeLaTeX x2` 的编译配方。保存文件或点击编译按钮即可一键完成全流程编译。
2.  **手动编译**：若需手动分步编译，请执行：`xelatex main` -> `biber main` -> `xelatex main` -> `xelatex main`。

## 声明

1. 中文参考文献引用需要特别说明。原模版规定，需要是APA格式译文在前，英文括号后，中文国标格式在后，这将是巨大的自动化调试–检验工作量，且对于中文文献【尚无】自动识别并导出其英文引用信息的方法。因此，请将国标格式的文献以字符串形式，手动添加到文献的`note`字段中（模板已配置将 `note` 字段内容置于条目末尾，并自动包裹英文圆括号，符合要求）。推荐使用人工查证+AI生成结合。
2. 由于参考文献数量庞杂，`biber`容易因PAR缓存问题卡住，请适时运行`rm -rf "$(biber --cache)"`以清除缓存。
3. 如具体使用教程等未尽之处，请以原始仓库为准。

## 格式Checklist

- 参考文献中不允许使用`uniquename`（即APA标准中用于区分同姓作者的前置首字母）
- 表名、图名使用Sentence Case
- 附录图表不计数、不汇总（与学校不统一）

## 后记

我不知道谁会再一次需要这个模版。我单纯是：厌倦Word调整格式、习惯了latex的工作流，并且讶异于我校的“主流专业”与“边缘专业”在这一意义上的又一隔阂。或许只有我会做这件事。

那么，欢迎，未来的同路人，前提是这个专业还能顽强不息地存续下去。

## License

本仓库基于 [BYRIO/BUPTBachelorThesis](https://github.com/BYRIO/BUPTBachelorThesis)（MIT License）修改，并沿用 [MIT License](LICENSE)。论文正文与摘要等内容归作者所有，引用请注明出处。
