# CKI Task Evidence Packet

任务证据包是一份 Markdown 记录，用于交接需要核对来源、处理冲突并由人作出决定的工作。它把任务范围、材料位置、当前判断和修订历史放在一起，方便下一位复核者查清结论的依据。

[开始试用](TRY_IT.md) · [方法说明](contract/TASK_EVIDENCE_PACKET.md) · [空白模板](templates/task-packet.md)

## 试用合成检验案例

两份材料对同一次检验记了不同数值。先用 A、B、C 判断哪些结论还缺证，再加入正式更正附页 D，记录数值如何更新、哪些问题仍需责任人确认。你可以直接复制模板，也可以先阅读填充示例。

[合成输入](examples/inspection-review/input.md) · [填充示例](examples/inspection-review/packet.md)

## 近期验证的 CKI 和 MOZI-TEMP 能力

| 能力 | 已验证范围 |
| --- | --- |
| 任务接续与文档交付 | 本地日用宿主的三项试验覆盖独立研究、DOCX/PDF 复核和取件。另做了入口恢复与回滚验证。 |
| 下一步工作建议 | 在固定的 OpenCode 原生对照场景中，候选能根据任务状态提示下一步。在重复等待的对照中，模型请求由 11 次降到 9 次。长期使用效果仍在观察。 |
| 公开数据交付 | 用公开的 NOAA 年均 CO₂ 数据验证了取数、来源记录以及 CSV 转 XLSX。复用了 Excel MCP Server 的 CSV 导入能力，并对生成的工作簿逐格核对。 |
| 技术吸纳评价 | 本地离线适配器可以对照质量、证据支持、知识增量、人工投入和净价值五个维度。已通过构造数据测试，实际收益需要业务对照。 |

以上是各项试验的验证范围。本仓提供任务证据包的手工试用和合成案例成品。

## 阅读合成案例成品

- [需求分析与模拟预审 PDF](cases/design-consulting/deliverables/需求分析与预审_合成示例.pdf)
- [规划研究摘录 PDF](cases/geoinformatics-roadmap/deliverables/规划研究摘录_合成示例.pdf)
- [低空安全任务证据包 PDF](cases/low-altitude-safety/deliverables/任务证据包_v1_阅读版.pdf)
- [低空安全研判简报 PDF](cases/low-altitude-safety/deliverables/研判简报_v1_阅读版.pdf)

## 许可

方法说明、空白模板、合成输入和填充示例共四份 Markdown 采用 CC BY 4.0，署名为刘晓东（Ludovic X LIU）。四份 PDF 和四张封面提供公开阅览，复用许可另定。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
