# CKI — Collaborative Knowledge Infrastructure

[简体中文](README.zh-CN.md)　·　**[Explore the architecture](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-B)**　·　[Open methods and examples](#open-methods-and-examples)　·　[Try MOZI-TEMP](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2)

**CKI is a research and engineering framework for human–AI collaboration in complex knowledge work.** It brings together professional judgment, institutional knowledge and teams of AI agents to frame problems, compare alternatives, coordinate action and evaluate results.

The long-term goal is to turn what one team learns into expertise others can use. In strategy, science and engineering, that means understanding why a team chose a course of action, what evidence changed its judgment, which predictions held up and when a different approach might work better.

[![CKI architecture overview. Knowledge modeling, contextual reasoning and human judgment guide task orchestration, multi-agent collaboration and quality assurance.](docs/architecture/CKI-B-EN.png)](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-B)

[Interactive overview](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-B) · [Technical architecture](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-A) · [Product view](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-C) · [English and Chinese diagrams](docs/architecture/README.md)

## How people, knowledge and AI agents work together

**Build a shared understanding.** Teams agree on the problem and what a good outcome would look like. A domain ontology connects the concepts, entities and rules that different specialists use. Experts surface tacit assumptions. AI agents search across sources for supporting evidence and counterexamples. Together they identify which uncertainties could change the decision.

**Put professional judgment in charge of the work.** People set priorities, weigh trade-offs and decide what to delegate. Agents can investigate, analyze, develop alternatives and review the work independently. When an independent assessment matters, reviewers examine the original records before seeing a proposed answer. Decision-makers can see where judgments differ and why.

**Learn from outcomes.** Teams compare what they expected with what happened. They ask whether a gap came from the way they framed the problem, the method they chose or the conditions in which they acted. Preserving the conditions and counterexamples alongside a successful method helps the next team decide what to reuse and what to test again.

Consider the [interactive scenario about scaling a pilot](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-B). Waiting times have fallen. Did a new process make the difference, or did temporary staffing help? The answer changes where the organization should invest. Select **Contextual Reasoning**, **Multi-Agent Collaboration** and **Feedback and Learning** to see how a team could design a follow-up trial, divide the investigation and refine the conditions for a wider rollout.

## Technical architecture

CKI connects two sets of relationships. **Evidence and judgment** explain why a claim holds and under what conditions. **Judgment and action** reveal who acted on it and what followed. Together they let a team trace a decision back to its sources or work back from an unexpected outcome to the assumptions and methods worth revisiting.

[![CKI technical architecture. Human oversight guides reasoning, teamwork, delivery and feedback. Six CKI Engineering Components support the workflow.](docs/architecture/CKI-A-EN.png)](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-A)

### CKI Engineering Components

| Component | Role in professional work |
| --- | --- |
| Multimodal capture | Connect documents, tables and verified transcripts to the original material so that key statements retain their context. |
| Semantic search | Combine meaning and keywords to find relevant sources across languages. Check the original passage, version and scope before citing it. |
| Evidence tracing and impact analysis | Identify evidence that supports or challenges a finding. Follow recorded references to see which analyses and deliverables a change affects. |
| Secure collaboration | Match models, tools and access to each role. Carry the goal, progress and open decisions through pauses, handoffs and restarts. |
| Targeted revisions | Connect calculations, charts, text and recommendations. Revise the affected work, keep the previous version and verify the result. |
| Content creation and review | Bring research, analysis, writing, visualization and presentation together. Independent reviewers check the final deliverable against its sources and acceptance criteria. |

[Explore the components](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-A). Permissions, data access, version history, independent review and cost management span the work. Assessing the total effort includes human review, retries and revisions.

### Research questions

- **Automated relationship discovery.** Can AI identify meaningful connections across sources that no one has recorded explicitly? Evaluation needs to account for missed links, false matches and the effort it takes to verify each one.
- **Decision simulation.** Which action would best distinguish competing explanations? Teams can record expected outcomes for each option and compare them with later observations to improve their predictions.

## MOZI-TEMP

**MOZI-TEMP is an AI system for reasoning and action, designed for individuals, teams and organizations.** It puts CKI methods to work in a product. The challenges people encounter while using it help shape the next round of research and engineering.

[![CKI product view. Human oversight, knowledge and reasoning, teamwork and delivery, and CKI Engineering Components work together. Research directions are marked separately.](docs/architecture/CKI-C-EN.png)](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-C)

[Explore the product view](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-C) · [Download v0.2.0 Preview 2 and SHA-256 checksum](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2) · [Setup and permissions](docs/MOZI-TEMP.md)

The diagram shows the broader architecture. The current preview runs on Macs with Apple silicon. Submit a task with supporting material, review the response and its evidence packet, and resume after a restart. Connect an OpenAI-compatible model endpoint or try the built-in fictional inspection with fixed responses and no model. Automated relationship discovery and decision simulation remain research topics.

**Before you start.** You supply the model service and any required credentials. Check what you may share before using a hosted service. File and command tools are off by default. If enabled, tools can run commands and modify files with your account permissions without further interactive approval. The preview is not notarized as a macOS app.

## Open methods and examples

This repository shares selected CKI methods, reproducible examples, a Python checker and the product preview. You can [explore the architecture online](https://infopg.github.io/cki-task-evidence-packet/architecture/CKI-Architecture.html#en-B) and try the materials below without installing MOZI-TEMP.

### Task Evidence Packet

A Task Evidence Packet records the goal, sources, findings, revisions and handoff. The next person can see why a finding changed, compare versions and identify who still needs to make a decision. Start with Markdown or a spreadsheet.

[Read the method](contract/TASK_EVIDENCE_PACKET.md) · [Blank template](templates/task-packet.md) · [Completed packet](examples/inspection-review/packet.md) · [Try the examples](TRY_IT.md)

### Reviewing an installed capacity growth rate

An [anonymized research review](cases/capacity-growth.md) examines how definitions, measurement dates and provisional data affect a growth claim. A separate synthetic example isolates the interval count. Year 0 to Year 10 spans ten annual intervals, giving a provisional compound annual growth rate of **4.81%**. Counting nine gives **5.36%**. The calculation illustrates sensitivity to the interval count. The cause of the original discrepancy remains open.

![Reviewers matched capacity definitions and dates. In a separate synthetic example, 100,000 MW in Year 0 rises to a provisional 160,000 MW in Year 10. The provisional compound annual growth rate is 4.81% over ten intervals. Nine intervals give 5.36% for comparison only.](docs/CKI-Capacity-Growth.png)

### One correction, three decisions

In a [fictional inspection](cases/inspection-review.md), the issued record reports **1.8 MΩ** and an unsigned note reports **1.6 MΩ**. A signed addendum confirms a transcription error. The team can now cite 1.6 MΩ. Independent quality verification and release approval still need their own evidence. [Compare the two packets](examples/inspection-review/packet.md) to see why only one finding changed.

![A signed correction resolves the conflicting insulation readings in favor of 1.6 MΩ. The original evidence packet remains available. Independent verification and release approval are still pending.](docs/CKI-Inspection-Review.png)

*Adapted from the [synthetic inspection records](examples/inspection-review/input.md) and [completed evidence packet](examples/inspection-review/packet.md) by Ludovic X LIU · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

### Run the Python example

With Python 3.10 or later, run these commands from the repository root. Choose a fresh output directory for each run.

```sh
python3 examples/inspection-review/check_outputs.py fixture --output ./inspection-demo
python3 examples/inspection-review/check_outputs.py check ./inspection-demo/packet-v0.md ./inspection-demo/packet-v1.md
```

The first command writes two synthetic reference packets. The second checks for expected claim identifiers, source markers and review statements. A reviewer still needs to compare the findings with the records.

[Walk through the inspection](TRY_IT.md#walk-through-the-inspection-review) · [Exercise instructions](TRY_IT.md#run-the-cki-source-example) · [Python source](examples/inspection-review/check_outputs.py)

## Licensing

The [inspection checker](examples/inspection-review/check_outputs.py) is available under the [MIT License](LICENSES/MIT.txt). The [method](contract/TASK_EVIDENCE_PACKET.md), [template](templates/task-packet.md), [inspection input](examples/inspection-review/input.md), and [completed packet](examples/inspection-review/packet.md) carry [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) notices and attribution.

Other materials are subject to their respective notices. The MOZI-TEMP distribution includes third-party license notices.
