# CKI 协同知识基础设施

[English](README.md) · [动手试用](TRY_IT.md) · [任务证据包](contract/TASK_EVIDENCE_PACKET.md) · [下载墨子智炬 MOZI-TEMP](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2)

**一份原始记录更正了，哪些判断需要重新审查？**

CKI（Collaborative Knowledge Infrastructure）让人与人工智能围绕同一项工作协作。团队可以从结论追溯到原始材料，按专业分工独立复核，再对照最初的目标检查成果。材料发生变化时，可以沿着引用关系找到受影响的图表和结论，明确哪些内容要改、哪些决定仍需由人作出。

![CKI 技术架构总览。知识建模、情境推理和人机决策贯穿任务编排、多智能体协作和质量审查。](docs/architecture/CKI-B-ZH.png)

[中英文交互式架构图](docs/architecture/CKI-Architecture.html) · [技术架构](#技术架构) · [产品展示](#产品展示) · [全部 PNG 和 SVG](docs/architecture/README.md)

下载交互式 HTML 文件，用浏览器打开，选择“中文”即可离线查看三种视图。

## 一次更正，三项判断

在一个虚构的检验案例中，正式记录写的是 **1.8 MΩ**，未签字的工作笔记写的是 **1.6 MΩ**。检验负责人随后签署更正附页，确认原记录存在抄录错误。这份更正能支持团队修改哪一项判断？

![签署的更正附页确认读数为 1.6 MΩ。原始记录和前一版判断均可追溯，独立质量核验和发布批准仍待完成。](docs/CKI-Inspection-Review.png)

*案例图由 Ludovic X LIU 根据[合成检验记录](examples/inspection-review/input.md)和[任务证据包示例](examples/inspection-review/packet.md)改编，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。*

| 核查事项 | 初次审查 | 收到更正附页后 |
| --- | --- | --- |
| 绝缘电阻读数 | A-03 和 B-02 的读数冲突 | 据 D-02 和 D-03 更正为 1.6 MΩ |
| 独立质量核验 | 缺少签署凭证 | 仍待核验 |
| 发布批准 | 只有申请记录 | 仍待批准 |

更正附页解决了读数冲突。独立核验人员仍需签署核验意见，发布决定由有权批准的人作出。对照两个版本，复核人可以看到哪一项判断发生了变化、依据是什么。

[阅读检验案例](cases/inspection-review.md) · [对照两版证据包](examples/inspection-review/packet.md)

## 技术架构

人确定工作目标、验收标准和授权范围。CKI 围绕这些要求组织知识、安排专业分工，并把复核意见落实到具体成果。

![CKI 技术分层。目标与专业判断指导认知、协作、交付和纠错，六组 CKI 工程组件为各环节提供支持。](docs/architecture/CKI-A-ZH.png)

| 技术特点 | 在工作中怎样发挥作用 |
| --- | --- |
| 业务知识建模 | 用业务本体把测量对象、仪器、记录与签署人联系起来，明确区分发布申请和发布批准。 |
| 多模态知识采集与智能语义搜索 | 结合语义和关键词，从文档、表格和经核验的语音记录中查找材料。引用前回到原文核对日期、语境和适用范围。 |
| 情境理解与人机协同决策 | 比较造成差异的多种解释，由专业人员判断哪份记录或哪次实测能够消除分歧。 |
| 智能任务编排与多智能体协作 | 研究、计算和审查围绕同一目标分工，各角色按职责使用资料和工具，审查者独立查验原件。 |
| 证据追溯与定向修订 | 从一项更正找到受影响的表格、图形和结论，保留原版，对修订成果重新核验。 |
| 智能纠错与经验复用 | 记录更正为何有效、适用于什么条件。遇到类似任务时，再检验这项经验是否仍然适用。 |

工作交接时一并保留授权范围、版本与复核记录，持续跟踪成本和质量。CKI 还在研究两个问题。系统识别出的业务关系能否经得起原始记录的检验？面对多种解释，能否预判哪一步行动最有助于消除分歧？

## 动手试用

### 1. 使用任务证据包

任务证据包记录目标、来源、判断、修订与交接。用 Markdown 或电子表格即可填写。

[阅读方法](contract/TASK_EVIDENCE_PACKET.md) · [空白模板](templates/task-packet.md) · [合成检验记录](examples/inspection-review/input.md) · [完整示例](examples/inspection-review/packet.md)

### 2. 复核两个案例

| 案例 | 可以检验的问题 |
| --- | --- |
| [装机容量增长率复核](cases/capacity-growth.md) | 匿名研究案例展示统计口径、测量日期和暂定数据如何影响结论。另附合成算例，供读者复算不同年度间隔数下的结果。 |
| [检验读数更正](cases/inspection-review.md) | 签署更正附页后，为什么只有一项判断改变？可[按步骤复核](TRY_IT.md#walk-through-the-inspection-review)。 |

在装机容量算例中，从第 0 年到第 10 年有 **10 个年度间隔**。用同一组起止值计算，暂定复合年增长率为 **4.81%**。若少算一年，结果会变成 **5.36%**，高出 0.55 个百分点。这个对照只说明间隔数的影响，原研究出现差异的原因仍需查证。

![合成算例从第 0 年的 100,000 MW 增至第 10 年暂定的 160,000 MW。按 10 个年度间隔计算，暂定复合年增长率为 4.81%。按 9 个间隔得到的 5.36% 只作敏感性比较。](docs/CKI-Capacity-Growth.png)

### 3. 运行 Python 示例

使用 Python 3.10 或更高版本，在仓库根目录运行以下命令。每次运行请选择新的输出目录。

```sh
python3 examples/inspection-review/check_outputs.py fixture --output ./inspection-demo
python3 examples/inspection-review/check_outputs.py check ./inspection-demo/packet-v0.md ./inspection-demo/packet-v1.md
```

第一条命令生成两版合成证据包。第二条检查判断编号、来源标记和待复核事项。判断是否合理，仍需复核人对照原始记录确认。

[操作说明](TRY_IT.md#run-the-cki-source-example) · [Python 源码](examples/inspection-review/check_outputs.py)

## 产品展示

CKI 工程组件把知识、协作与专业判断联系起来。在墨子智炬预览版中，每一轮完成后，任务、答复和证据包都会一起保存。重启后可以接着上一轮的记录继续工作。

![CKI 产品展示。人的目标与授权、知识与认知、协作与交付、CKI 工程组件相互衔接，待验证的研究方向单独标明。](docs/architecture/CKI-C-ZH.png)

### 试用墨子智炬 MOZI-TEMP

预览版适用于搭载 **Apple 芯片的 Mac**。可连接兼容 OpenAI 接口的模型服务，也可以使用固定答复运行自带的模拟检验案例，无需配置模型。

[下载 MOZI-TEMP v0.2.0 预览版 2 和 SHA-256 校验文件](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2) · [设置、使用与权限说明](docs/MOZI-TEMP.md)

模型服务和所需凭据由使用者提供。使用托管服务前请确认材料的共享范围。文件和命令工具默认关闭，启用后可直接以当前账户的权限运行命令和修改文件，执行前不会逐次征求确认。预览版尚未通过 macOS 应用公证。

架构图展示 CKI 的整体设计，预览版开放其中部分功能。业务关系自动识别和决策推演仍处于研究验证阶段。不同模型和实际工作条件下的效果仍需评估。

## 许可

[检验示例校验脚本](examples/inspection-review/check_outputs.py)采用 [MIT 许可](LICENSES/MIT.txt)。[方法](contract/TASK_EVIDENCE_PACKET.md)、[模板](templates/task-packet.md)、[检验输入](examples/inspection-review/input.md)和[完整证据包](examples/inspection-review/packet.md)各自附有 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可及署名说明。

其他材料以各自的声明为准。MOZI-TEMP 发行包内附第三方许可声明。
