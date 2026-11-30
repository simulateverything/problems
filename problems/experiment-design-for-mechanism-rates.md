---
id: experiment-design-for-mechanism-rates
title: Choosing the next ignition experiment to constrain a mechanism
short: Picks the experimental conditions where a new measurement would most reduce the uncertainty in a combustion mechanism, so that lab time is spent well.
field: chemistry
tags:
- experiment-design
- combustion
- uncertainty
- ignition
- active-learning
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Combustion labs could plan a small set of measurements that cuts the uncertainty in a mechanism much more than an arbitrary set would.
target:
- metric: Reduction in predicted uncertainty of ignition delay across held-out conditions, after the suggested measurements are added
  goal: ≥ 40% compared with random choice of the same number of experiments
- metric: Accuracy of the mechanism on a held-out set of ignition experiments, after the suggested experiments are used to update it
  goal: ≤ 10% mean relative error
- metric: Wall time to rank 200 candidate conditions for measurement, one 32-core CPU node
  goal: ≤ 1 day
compute: Ranking candidate experiments needs uncertainty analyses over many conditions, which is a day-scale run for a medium-sized mechanism on a CPU node.
starting_points:
- name: Cantera
  url: https://github.com/Cantera/cantera
  note: Open-source kinetics toolkit that runs the simulations used to rank candidate experiments.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Measuring ignition delays is slow and costly, and a laboratory can run only a few experiments a week. Most experiments do not constrain the mechanism much, because the conditions they cover are already well predicted, or because the rates they depend on are known.

Choosing the right conditions is a design problem. It needs a ranking of candidate experiments by how much each would reduce the uncertainty of the predictions that matter.

The task is to build a tool that ranks candidate ignition experiments by their value for constraining a mechanism, and to show that the suggested experiments reduce uncertainty on held-out conditions more than a random choice.

## Why it matters

Combustion laboratories and mechanism developers would use it on day one to plan their next round of measurements. It turns a list of possible experiments into a short, justified plan.

## The benchmark

Status: **needed**.

Reference data are measured ignition delays from published shock-tube and rapid-compression experiments. The benchmark keepers hold out a set of conditions that is not used when ranking the candidates, and that is measured after the ranking is frozen. The harness reports the uncertainty reduction and the held-out accuracy on the stated CPU node.

## What exists today

Sensitivity-based choices of experiments are used in combustion research, and some groups use simple active-learning schemes. Ranking many candidate conditions at once is less common. Few tools are open, and few are tested with experiments chosen before the held-out measurements are made.

## Where to start

Start with a mechanism and a set of candidate ignition conditions. Compute the uncertainty of each prediction and rank the conditions by the reduction they would give. Choose a small set and simulate the effect of measuring it. Test the rank against random choices on conditions held out from the ranking. Record the assumptions used for the uncertainties.

## What counts

Meets the target if the uncertainty-reduction and held-out accuracy lines both hold, relative to random choice. Partial credit goes to a ranking that beats random choice on the uncertainty line, even if it misses the accuracy target.
