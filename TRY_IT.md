# Try the evidence workflow

Start with the fictional inspection to see how a claim changes when stronger evidence arrives. A second exercise lets you try the same method with five rows of synthetic readings.

## Walk through the inspection review

1. Read the initial records in the [fictional inspection input](examples/inspection-review/input.md). Write down the two readings and cite A-03 and B-02.
2. Compare your first assessment with the initial packet in the [completed example](examples/inspection-review/packet.md). Record which decisions still need review.
3. Add the signed correction from the second half of the input. Update the finding to 1.6 MΩ, cite D-02, and keep the initial packet available.
4. Compare your revision with the revised packet. Independent quality verification and release approval still require their respective reviewers.


## Run the CKI source example

With Python 3.10 or later, run these commands from the repository root. Choose a new output directory on each run.

```sh
python3 examples/inspection-review/check_outputs.py fixture --output ./inspection-demo
python3 examples/inspection-review/check_outputs.py check ./inspection-demo/packet-v0.md ./inspection-demo/packet-v1.md
```

The first command writes the two published fixture packets. In the initial packet, the readings conflict. In the revised packet, the signed correction supports 1.6 MΩ. The checker verifies the expected claim identifiers, citation markers, and pending review statements. Use the same checker with two Markdown packets produced by another application for this case. A reviewer can then compare the actual conclusions and references with the [synthetic input](examples/inspection-review/input.md).

[Example source](examples/inspection-review/check_outputs.py) · [MIT License](LICENSES/MIT.txt)

## Try the method in a spreadsheet

Open the [synthetic readings for Organization B](examples/readings/synthetic-readings.csv). Review the mean at each endpoint and determine whether all five rows describe one observation site.

- Cite the first and last rows. They record 390.20 ppm and 396.00 ppm, a difference of 5.80 ppm.
- Record the two station labels. A claim about a continuous trend at one site requires a comparable series and supporting measurement information.
- Suppose the Year 5 row is corrected to 395.80 ppm. Cite that correction, record the revised difference of 5.60 ppm, and preserve the earlier result.

Use the [blank packet](templates/task-packet.md) to record the task, sources, findings, revision, and handoff.
