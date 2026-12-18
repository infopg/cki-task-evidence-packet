# Country A · Reviewing a capacity growth claim

In an anonymized research review, the team checked a reported annual growth rate for installed capacity. The review matched the two capacity totals to their measurement dates, reconciled a category omitted by an earlier data selection, and carried the provisional status of the final endpoint into the derived result. Recording the stated rate and the recalculation together made the discrepancy reviewable.

![Reviewers matched capacity definitions and dates. In a separate synthetic example, 100,000 MW in Year 0 rises to a provisional 160,000 MW in Year 10. The provisional compound annual growth rate is 4.81% over ten intervals. Nine intervals give 5.36% for comparison only.](../docs/CKI-Capacity-Growth.png)

## Reproduce the interval check

The following worked example uses synthetic totals and dates.

| Input or calculation | Result | What to record |
| --- | --- | --- |
| Initial capacity | 100,000 MW in Year 0 | Match the scope of capacity at both endpoints. |
| Final capacity | 160,000 MW in Year 10, provisional | Carry the provisional label into the result. |
| Ten annual intervals | 4.81% per year | Year 0 to Year 10 spans ten annual intervals. |
| Nine annual intervals | 5.36% per year | Sensitivity to one fewer interval. |

Calculate the compound annual growth rate as `((end / start)^(1 / intervals) - 1) × 100`. Preserve the endpoint dates, interval count, scope of the series, and provisional status so a reviewer can reproduce the assessment.

[Read the evidence packet method](../contract/TASK_EVIDENCE_PACKET.md)
