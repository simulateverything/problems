---
id: generative-design-of-high-entropy-alloys
title: Generative design of high-entropy alloy compositions for hardness
short: A model that proposes new mixtures of several metals, aiming at alloys that are both stable and hard.
field: materials
tags:
- high-entropy-alloys
- generative-models
- hardness
- alloy-design
- composition
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Alloy designers could pick a short list of multi-metal compositions to make and test, instead of trying the combinations by hand.
target:
- metric: Hardness of held-out compositions against measured hardness from published studies of high-entropy alloys
  goal: Mean absolute error ≤ 50 HV
- metric: Phase stability of proposed compositions against a reference thermodynamic estimate, on a held-out set
  goal: Correct in ≥ 80 % of cases
- metric: Time to propose and score 10⁴ compositions, one laptop CPU
  goal: ≤ 1 hour
compute: A laptop for proposals and scoring. Training on the hardness data is a small job on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

High-entropy alloys mix five or more metals in similar amounts. The number of possible mixtures is very large, and the properties are hard to predict from the elements alone. Hardness, which matters for wear and tool life, depends on the phases that form and on how the metals are arranged, and it is often measured only after casting.

A generative model could propose compositions that are likely to be single-phase and hard, and a screening step could drop those that are likely to separate. The data are small and noisy, and many measured alloys were processed in different ways, which makes learning harder.

The ask is a generative model for alloy compositions, which proposes new mixtures with high predicted hardness and a stable phase, checked on held-out compositions from published studies, with honest error bars.

## Why it matters

Alloy developers in tool, turbine and wear-resistant component industries would use it on day one. They would generate a list of compositions, check the stability estimate, and choose a few to cast and measure.

## The benchmark

Status: **needed**.

Reference data are measured hardness and phase observations from published studies of high-entropy alloys, with the processing route recorded. Phase stability references come from a standard thermodynamic estimate for each composition. The benchmark keepers hold back a held-out set of alloy families, which is not released. The harness reports the hardness error and the phase agreement on the held-out set, and times the proposal step on one laptop CPU.

## What exists today

Machine-learned models have been fitted to hardness data for some high-entropy alloy families, and phase prediction rules exist for simple cases. Results are often reported for one family, with random splits that test close neighbours of the training data. No open generative model for these alloys is known to me that is tested on held-out families.

## Where to start

Collect measured hardness and phase data from published studies, and record the processing route. Train a simple model that predicts hardness and phase from composition, and test it on held-out alloy families, not random splits. Add a generator that proposes compositions in the stable region of the model. Report the error for each family, since a good average can hide a poor family.

## What counts

Meeting the target needs the hardness error, the phase agreement and the timing together. Partial results are a model that predicts hardness within the limit on held-out families, and a proposal step that stays inside the predicted stable region.
