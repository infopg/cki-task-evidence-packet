# CKI — Collaborative Knowledge Infrastructure

**Helping people and AI reason with knowledge, act on evidence, and learn from experience.**

[Download MOZI-TEMP](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2) · [Try the examples](TRY_IT.md) · [Explore the method](contract/TASK_EVIDENCE_PACKET.md)

## Why CKI?

AI systems can generate answers, analyze documents, write code, and use tools. Professional work also requires an understanding of what the evidence supports, which assumptions remain uncertain, who can authorize an action, and whether the result serves its intended purpose.

CKI explores how people and AI can work together across this entire process. Our research connects knowledge representation, collaborative reasoning, predictive thinking, controlled action, independent verification, and learning from experience.

![CKI research loop from ontology to human–AI reasoning, authorized action, verification and learning. JEPA inspires research on choosing what to check next.](docs/CKI-From-Ontology-to-JEPA.png)

## What changes when new evidence arrives?

In a fictional inspection, an original record reports **1.8 MΩ**. An unsigned note reports **1.6 MΩ**. A signed correction later confirms the second measurement.

![A signed correction resolves the conflicting insulation readings in favor of 1.6 MΩ. The original evidence packet remains available. Independent verification and release approval are still pending.](docs/CKI-Inspection-Review.png)

*Adapted from the [synthetic inspection records](examples/inspection-review/input.md) and [completed evidence packet](examples/inspection-review/packet.md) by Ludovic X LIU · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

| Finding | Initial assessment | After the correction |
| --- | --- | --- |
| Insulation resistance | Conflicting evidence | Corrected to 1.6 MΩ |
| Independent quality verification | Pending | Pending |
| Release approval | Pending | Pending |

The correction resolves the measurement conflict. Independent verification and release approval still require their respective reviewers. The earlier assessment remains available so another person can see exactly why the finding changed.

[Explore the inspection case](cases/inspection-review.md) · [Compare both assessments](examples/inspection-review/packet.md)

![CKI technical architecture. People set goals and permissions. Evidence guides agent coordination, independent review and knowledge updates. The JEPA branch is a research direction.](docs/CKI-Technical-Architecture.png)

## Research foundations

### Knowledge representation and ontology

Professional knowledge depends on the meaning of concepts, the relationships between objects, and the conditions under which a statement remains valid. CKI draws on ontology-based approaches to connect definitions, evidence, constraints, and decisions. When a source changes, which conclusions need to be reconsidered, and which remain valid?

### Human–AI collaborative reasoning

People contribute goals, domain expertise, values, and judgment. AI can help organize information, explore alternatives, identify inconsistencies, and examine assumptions. CKI studies how these contributions can complement each other while preserving human responsibility for consequential decisions.

### Predictive reasoning and action

Inspired by research on [Joint Embedding Predictive Architectures (JEPA)](https://arxiv.org/abs/2301.08243), CKI explores how to retain the features of a situation that matter for the next decision. When several actions are available, what would each one reveal? Which observation would change our understanding?

This is an active research direction. The public preview does not include a trained JEPA model.

### Evidence, verification, and falsification

A conclusion becomes easier to review when its supporting evidence, assumptions, alternatives, and limitations are visible. CKI encourages reviewers to look for observations that could distinguish competing explanations or overturn an existing judgment.

### Learning from experience

Knowledge becomes useful when it changes what someone does. CKI studies how previous findings, corrections, and unsuccessful attempts can inform future decisions while preserving the conditions under which those lessons apply.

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

### 4. Try MOZI-TEMP

MOZI-TEMP brings selected CKI capabilities into a working application for **Apple silicon macOS**. Connect an OpenAI-compatible model endpoint, start a task with instructions and supporting material, review the response and evidence packet, and continue after a restart. You can also run a self-contained synthetic inspection with fixed responses and no model.

[Download MOZI-TEMP v0.2.0 Preview 2 and SHA-256 checksum](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2) · [Setup, usage, and permissions](docs/MOZI-TEMP.md)

You supply the model service and any required credentials. Check what you may share before using a hosted service. File and command tools are off by default. If enabled, tools can run commands and modify files with your account permissions without further interactive approval. The preview is not notarized as a macOS app.

## Research and development

Current work also explores adaptive multi-agent collaboration, knowledge revision and memory control, long-running task continuity, and knowledge transfer across tasks. The public materials demonstrate selected methods and capabilities. Their effectiveness across domains, models, and real-world operating conditions remains under evaluation.

## Licensing

The [inspection checker](examples/inspection-review/check_outputs.py) is available under the [MIT License](LICENSES/MIT.txt). The [method](contract/TASK_EVIDENCE_PACKET.md), [template](templates/task-packet.md), [inspection input](examples/inspection-review/input.md), and [completed packet](examples/inspection-review/packet.md) carry [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) notices and attribution.

Other materials are subject to their respective notices. The MOZI-TEMP distribution includes third-party license notices.
