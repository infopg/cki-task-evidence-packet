# CKI 协同知识基础设施

[English](README.md)　·　**[在线探索技术架构](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-B)**　·　[开放方法与案例](#开放方法与案例)　·　[试用墨子智炬](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2)

**CKI（Collaborative Knowledge Infrastructure）是一套面向人机协同认知与行动的研究与工程体系。** 它将人的专业判断、组织积累的知识与多智能体协作结合起来，支持跨专业团队共同界定问题、比较方案、组织实施和评估成效。

CKI 的长期目标是让一次实践中获得的认识成为整个组织可以运用的能力。在战略研究、科研管理和工程决策中，后续团队既能了解前人为何选择某条路径，也能看到哪些证据改变了判断、哪些预期得到了验证，以及换一种条件后哪些做法仍然适用。

[![CKI 技术架构总览。知识建模、情境推理和人机决策贯穿任务编排、多智能体协作和质量审查。](docs/architecture/CKI-B-ZH.png)](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-B)

[打开交互式总览](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-B) · [查看技术分层](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-A) · [浏览产品视图](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-C) · [中英文高清图与源图](docs/architecture/README.md)

## 人、知识与智能体如何协同

**让分散的知识形成共同认识。** 团队首先明确要解决的问题和衡量成效的标准。业务本体把不同专业的概念、对象、关系和规则联系起来。人的经验可以揭示隐含条件，智能体可以跨材料寻找依据和反例。团队据此区分哪些是事实，哪些仍是假设，哪些分歧会改变行动选择。

**让专业判断指导多智能体协作。** 人确定方向、价值取舍和授权范围。研究、分析、方案设计与独立审查围绕同一目标分工。需要独立判断时，审查者先依据原始材料形成意见，再与已有方案对照。不同意见连同依据一起交给决策者。

**让行动结果推动能力积累。** 团队把实际结果与预期对照，判断偏差来自问题理解、方法选择，还是执行条件。经验证的做法连同适用条件和反例一起保留。下一支团队可以据此决定哪些经验值得沿用，哪些需要重新验证。

在[试点推广的交互示例](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-B)中，服务等候时间缩短，可能源于流程优化，也可能源于临时增派人手。两种解释对应不同的投资决策。点击图中的“情境理解与推理”“多智能体协作”和“智能纠错与经验复用”，可以看到团队如何设计下一轮验证、分工查证并调整推广条件。

## 技术架构

CKI 同时组织两类关系。**证据与判断的关系**解释一项主张为什么成立、在什么条件下成立。**判断与行动的关系**说明谁据此采取了什么行动、得到了什么结果。把两者连接起来，团队既能从一项决策追溯到原始依据，也能从实际结果反查需要修正的假设和方法。

[![CKI 技术分层。目标与专业判断指导认知、协作、交付和纠错，六组 CKI 工程组件为各环节提供支持。](docs/architecture/CKI-A-ZH.png)](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-A)

### CKI 工程组件

| 组件 | 在专业工作中的作用 |
| --- | --- |
| 多模态知识采集 | 将文档、数据表和经核验的语音记录关联到原始材料，保留关键表述的上下文。 |
| 智能语义搜索 | 结合语义与关键词，跨语言、跨资料查找相关知识，回到原文核实版本与适用范围。 |
| 证据追溯与影响分析 | 标明哪些证据支持或质疑一项判断。来源变化时，沿已有引用找到受影响的分析与成果。 |
| 任务管理与安全协作 | 根据专业分工配置模型、工具和资料权限。任务暂停、交接或恢复时，保留目标、进度和未决事项。 |
| 成果关联与定向修订 | 将计算、图表、正文和决策建议联系起来。修订受影响的部分，保留原版并核验新版本。 |
| 专业内容生产与校验 | 贯通研究、计算、写作、制图与演示。独立复核人对照原件和验收标准检查最终成果。 |

[在线查看各组件的分工](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-A)。授权、数据边界、版本、独立审查和成本管理贯穿各环节。评估协作成效时，还要计入人工复核、失败重试和返修的投入。

### 正在研究的问题

- **业务关系自动识别**　系统能否从分散的材料中发现尚未明确记录的关联？验证时既要看哪些关系能得到原件支持，也要检查误判、遗漏和人工核验成本。
- **决策推演**　面对多种解释，哪一步行动最有助于区分它们？团队可以事先写下各方案的预期结果，再用实际观察检验和修正预判。

## 墨子智炬 MOZI-TEMP

**墨子智炬是基于 CKI 的智能认知与行动系统，面向个人、团队和组织。** CKI 提供理论、方法和工程支撑。墨子智炬将这些能力带入实际工作，使用中的问题与反馈又为改进 CKI 提供依据。

[![CKI 产品展示。人的目标与授权、知识与认知、协作与交付、CKI 工程组件相互衔接，待验证的研究方向单独标明。](docs/architecture/CKI-C-ZH.png)](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-C)

[浏览产品视图](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-C) · [下载 v0.2.0 预览版 2 和 SHA-256 校验文件](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2) · [设置与权限说明](docs/MOZI-TEMP.md)

图中展示整体架构。当前预览版面向搭载 Apple 芯片的 Mac，支持提交任务与材料、查看答复和任务证据包、重启后继续工作。可以连接兼容 OpenAI 接口的模型服务，或通过内置的固定答复体验模拟检验流程。业务关系自动识别和决策推演仍待验证。

**使用前请留意权限。** 模型服务和所需凭据由使用者提供。使用托管服务前请确认材料的共享范围。文件和命令工具默认关闭，启用后可直接以当前账户的权限运行命令和修改文件，执行前不会逐次征求确认。预览版尚未通过 macOS 应用公证。

## 开放方法与案例

本仓库公开 CKI 的部分工作方法、可复算案例、校验脚本和产品预览。可以先在浏览器中体验[交互式架构图](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#zh-B)，也可以从以下材料开始，无需安装墨子智炬。

### 任务证据包

任务证据包把目标、来源、判断、修订和交接记录在一起。接手者能看到关键判断的依据、前后版本的差异，以及哪些决定还需要由谁作出。用 Markdown 或电子表格即可试用。

[阅读方法](contract/TASK_EVIDENCE_PACKET.md) · [空白模板](templates/task-packet.md) · [完整示例](examples/inspection-review/packet.md) · [试用指南](TRY_IT.md)

### 装机容量增长率复核

[匿名研究案例](cases/capacity-growth.md)展示统计范围、测量日期与暂定数据如何影响结论。下面的合成算例单独检验年度间隔的影响。第 0 年至第 10 年有 10 个间隔，暂定复合年增长率为 **4.81%**。少算一个间隔，结果变为 **5.36%**。这项计算不能确定原研究产生差异的原因。

![合成算例从第 0 年的 100,000 MW 增至第 10 年暂定的 160,000 MW。按 10 个年度间隔计算，暂定复合年增长率为 4.81%。按 9 个间隔得到的 5.36% 只作敏感性比较。](docs/CKI-Capacity-Growth.png)

### 一次更正，三项判断

在[虚构检验案例](cases/inspection-review.md)中，正式记录为 **1.8 MΩ**，未签字的笔记为 **1.6 MΩ**。负责人签署的更正附页确认了抄录错误。读数可以改为 1.6 MΩ，独立质量核验和发布批准仍需各自的凭证。对照[初版与修订版](examples/inspection-review/packet.md)，可以看到为什么只有一项判断改变。

![签署的更正附页确认读数为 1.6 MΩ。原始记录和前一版判断均可追溯，独立质量核验和发布批准仍待完成。](docs/CKI-Inspection-Review.png)

*案例图由 Ludovic X LIU 根据[合成检验记录](examples/inspection-review/input.md)和[任务证据包示例](examples/inspection-review/packet.md)改编，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。*

### 运行 Python 示例

使用 Python 3.10 或更高版本，在仓库根目录运行以下命令。每次运行请选择新的输出目录。

```sh
python3 examples/inspection-review/check_outputs.py fixture --output ./inspection-demo
python3 examples/inspection-review/check_outputs.py check ./inspection-demo/packet-v0.md ./inspection-demo/packet-v1.md
```

第一条命令生成两版合成证据包。第二条检查判断编号、来源标记和待复核事项。结论是否合理，仍需复核人对照原始记录确认。

[分步复核](TRY_IT.md#walk-through-the-inspection-review) · [运行说明](TRY_IT.md#run-the-cki-source-example) · [Python 源码](examples/inspection-review/check_outputs.py)

## 许可

[检验示例校验脚本](examples/inspection-review/check_outputs.py)采用 [MIT 许可](LICENSES/MIT.txt)。[方法](contract/TASK_EVIDENCE_PACKET.md)、[模板](templates/task-packet.md)、[检验输入](examples/inspection-review/input.md)和[完整证据包](examples/inspection-review/packet.md)各自附有 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可及署名说明。

其他材料以各自的声明为准。MOZI-TEMP 发行包内附第三方许可声明。
