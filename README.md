# CKI — Collaborative Knowledge Infrastructure

[简体中文](README.zh-CN.md) · [Try the examples](TRY_IT.md) · [Explore the method](contract/TASK_EVIDENCE_PACKET.md) · [Download MOZI-TEMP](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2)

**When the evidence changes, which decisions need a second look?**

CKI helps people and AI connect each finding to its sources, coordinate specialist work, and check the final result against the original goal. When a document changes, reviewers can trace its impact, revise the affected conclusions, and see who still needs to make a decision.

![CKI architecture overview. Knowledge modeling, contextual reasoning and human judgment guide task orchestration, multi-agent collaboration and quality assurance.](docs/architecture/CKI-B-EN.png)

[Interactive architecture](docs/architecture/CKI-Architecture.html) · [Technical architecture](#technical-architecture) · [Product showcase](#product-showcase) · [All diagrams in English and Chinese](docs/architecture/README.md)

Download the interactive HTML file and open it in a browser to explore all three views offline.

## One correction, three decisions

In a fictional inspection, the issued report records **1.8 MΩ**. An unsigned note says **1.6 MΩ**. A signed addendum identifies a transcription error. Which finding can the team revise?

![A signed correction resolves the conflicting insulation readings in favor of 1.6 MΩ. The original evidence packet remains available. Independent verification and release approval are still pending.](docs/CKI-Inspection-Review.png)

*Adapted from the [synthetic inspection records](examples/inspection-review/input.md) and [completed evidence packet](examples/inspection-review/packet.md) by Ludovic X LIU · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

| Finding | Initial assessment | After the correction |
| --- | --- | --- |
| Insulation resistance | Conflicting evidence | Corrected to 1.6 MΩ |
| Independent quality verification | Pending | Pending |
| Release approval | Pending | Pending |

The correction resolves the measurement conflict. Independent verification and release approval still require their respective reviewers. The earlier assessment remains available so another person can see exactly why the finding changed.

[Explore the inspection case](cases/inspection-review.md) · [Compare both assessments](examples/inspection-review/packet.md)

## Technical architecture

People set the goal, define what counts as acceptable work, and decide who can act. CKI organizes knowledge, specialist tasks and review around those decisions.

![CKI technical architecture. Human oversight guides reasoning, teamwork, delivery and feedback. Six CKI Engineering Components support the workflow.](docs/architecture/CKI-A-EN.png)

| Capability | How it works in practice |
| --- | --- |
| Knowledge modeling | A domain ontology links a measurement to the instrument, the record and the person who signed it. A release request and a release approval remain distinct. |
| Multimodal capture and semantic search | Search across documents, tables and verified transcripts by meaning and keywords. Check the original passage, date and scope before citing it. |
| Reasoning with domain experts | Compare explanations for a discrepancy. An expert can identify the record or observation that would settle it. |
| Task orchestration and multi-agent collaboration | Separate research, calculation and review. Agents share the goal while working with the sources and tools each role needs. Reviewers can check the originals independently. |
| Evidence tracing and targeted revisions | Trace a change to the tables, charts and conclusions that depend on it. Verify the revised figures against the source and retain the earlier version. |
| Feedback and learning | Record why a correction worked and where it applies. A later task can test whether the same approach helps under different conditions. |

Permissions, version history, independent review, cost and quality checks follow the work across handoffs. Two questions remain under study. Can CKI identify new relationships that hold up against the source records? Can it predict which next action would best distinguish competing explanations?

## Try CKI

### 1. Use the Task Evidence Packet

A Task Evidence Packet records a task, its sources, findings, revisions, and handoff. You can fill it in by hand using Markdown or a spreadsheet.

[Read the method](contract/TASK_EVIDENCE_PACKET.md) · [Start with a blank template](templates/task-packet.md) · [Read the synthetic records](examples/inspection-review/input.md) · [Review a completed example](examples/inspection-review/packet.md)

### 2. Explore the cases

| Case | What you can explore |
| --- | --- |
| [Capacity growth review](cases/capacity-growth.md) | An anonymized research account shows how definitions, measurement dates, and provisional data affect a conclusion. A separate synthetic calculation lets you test the effect of changing the interval count. |
| [Inspection correction](cases/inspection-review.md) | A fictional signed correction changes one finding while leaving two decisions open. [Walk through the revision](TRY_IT.md#walk-through-the-inspection-review). |

![Reviewers matched capacity definitions and dates. In a separate synthetic example, 100,000 MW in Year 0 rises to a provisional 160,000 MW in Year 10. The provisional compound annual growth rate is 4.81% over ten intervals. Nine intervals give 5.36% for comparison only.](docs/CKI-Capacity-Growth.png)

### 3. Run the Python example

With Python 3.10 or later, run these commands from the repository root. Choose a fresh output directory for each run.

```sh
python3 examples/inspection-review/check_outputs.py fixture --output ./inspection-demo
python3 examples/inspection-review/check_outputs.py check ./inspection-demo/packet-v0.md ./inspection-demo/packet-v1.md
```

The first command writes two synthetic reference packets. The second checks for expected claim identifiers, source markers, and review statements. A reviewer still needs to compare the findings with the records.

[Exercise instructions](TRY_IT.md#run-the-cki-source-example) · [Python source](examples/inspection-review/check_outputs.py)

## Product showcase

The diagram shows how CKI Engineering Components support professional work. In the MOZI-TEMP preview, each completed turn links a request, a response and an evidence packet. The next turn builds on that record.

![CKI product view. Human oversight, knowledge and reasoning, teamwork and delivery, and CKI Engineering Components work together. Research directions are marked separately.](docs/architecture/CKI-C-EN.png)

### Try MOZI-TEMP

MOZI-TEMP brings selected CKI capabilities into a working application for **Apple silicon macOS**. Connect an OpenAI-compatible model endpoint, start a task with instructions and supporting material, review the response and evidence packet, and continue after a restart. You can also run a self-contained synthetic inspection with fixed responses and no model.

[Download MOZI-TEMP v0.2.0 Preview 2 and SHA-256 checksum](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2) · [Setup, usage, and permissions](docs/MOZI-TEMP.md)

You supply the model service and any required credentials. Check what you may share before using a hosted service. File and command tools are off by default. If enabled, tools can run commands and modify files with your account permissions without further interactive approval. The preview is not notarized as a macOS app.

The diagrams cover the broader CKI architecture. Automated relationship discovery and decision simulation are research topics pending validation. Performance across different models and working conditions is still under evaluation.

## Licensing

The [inspection checker](examples/inspection-review/check_outputs.py) is available under the [MIT License](LICENSES/MIT.txt). The [method](contract/TASK_EVIDENCE_PACKET.md), [template](templates/task-packet.md), [inspection input](examples/inspection-review/input.md), and [completed packet](examples/inspection-review/packet.md) carry [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) notices and attribution.

Other materials are subject to their respective notices. The MOZI-TEMP distribution includes third-party license notices.
