# CKI and MOZI-TEMP

CKI helps reviewers trace a finding back to its evidence, record what remains open, and carry the work forward when new material arrives. MOZI-TEMP is the product that brings this workflow into a single installation.

[Download the macOS preview](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.1) · [Try the inspection workflow](TRY_IT.md) · [Read the method](contract/TASK_EVIDENCE_PACKET.md) · [Run the source example](TRY_IT.md#run-the-cki-source-example)

## Two cases

| Case | What the review establishes |
| --- | --- |
| [Country A · Capacity growth review](cases/capacity-growth.md) | An anonymized research account shows how consistent endpoints, annual intervals, and provisional data affect a growth conclusion. A separate synthetic calculation can be reproduced by hand. |
| [Organization A · Inspection correction](cases/inspection-review.md) | A fictional signed correction changes a disputed measurement. The evidence packet retains the earlier conflict and shows which decisions still need a reviewer. |

## Use the method

Record the task and its limits, point each claim to a precise source, preserve conflicting or missing evidence, and identify the person responsible for the next decision. A later correction can change the relevant finding while preserving the evidence and earlier assessment a reviewer needs.

Start with the [blank packet](templates/task-packet.md), follow the [synthetic inputs](examples/inspection-review/input.md), and compare the [completed packet](examples/inspection-review/packet.md).

## Product preview

The [MOZI-TEMP preview notes](docs/MOZI-TEMP.md) explain how to connect a model, run a general task, generate an evidence packet, and continue the task after restarting. The [inspection exercise](TRY_IT.md#walk-through-the-inspection-review) lets you review an initial packet, new evidence, and a revised finding.

## CKI source example

The [inspection packet checker](examples/inspection-review/check_outputs.py) writes the two synthetic reference packets and checks the corresponding findings and source markers in packet files. Run the [two-step exercise](TRY_IT.md#run-the-cki-source-example) with Python. The script is released under the [MIT License](LICENSES/MIT.txt).
