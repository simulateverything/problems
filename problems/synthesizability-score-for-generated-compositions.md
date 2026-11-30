---
id: synthesizability-score-for-generated-compositions
title: Synthesizability score for generated inorganic compositions
short: A score that estimates how likely a proposed inorganic compound is to be made in a lab, so that generated candidates can be ranked by realism.
field: materials
tags:
- synthesizability
- composition
- machine-learning
- materials-design
- screening
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Synthesis teams could drop the proposals that no lab is likely to make, and spend their time on the ones that could be grown.
target:
- metric: Separation of known synthesized compounds from held-out hypothetical compositions, measured as area under the ROC curve
  goal: ≥ 0.85
- metric: Agreement with a set of compounds whose synthesis was reported after the training data were frozen
  goal: ≥ 70 % of the later compounds ranked in the top half
- metric: Time to score 10⁶ compositions, one laptop CPU
  goal: ≤ 5 minutes
compute: A laptop for scoring. Training is a small job on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A generative model can propose many compositions that obey the rules of chemistry, but most of them will never be made in a lab. Ranking proposals by how close they are to known compounds is a rough guide. A score that reflects how often chemists have made similar compounds would be more useful.

The data are biased. Known compounds are those that have been made, and failed attempts are rarely published. A model trained on the known set will learn the habits of past chemists as much as real limits on synthesis. Any score should say what it cannot tell.

The ask is a fast score that takes a composition and returns how likely it is to be a real, makeable compound, with honest tests on held-out and later-reported compounds, and a clear statement of its limits.

## Why it matters

Teams that propose new compounds for batteries and catalysts would use it on day one. They would sort the generated list by the score, and pick the top candidates for synthesis planning.

## The benchmark

Status: **needed**.

Reference data are known compositions from a public inorganic database, and hypothetical compositions generated with the same chemistry rules. The benchmark keepers hold back a held-out set of compositions, and a set of compounds reported after the training data were frozen, neither of which is released. The harness reports the area under the ROC curve on the held-out set, the ranking of the later compounds, and the time on one laptop CPU.

## What exists today

Published work uses several approaches, such as learning from known compositions with a classifier, or using crystal-structure energies as a proxy. These are reported on different test sets, and their results are hard to compare. No open score is known to me that is tested on a set of compounds reported after training, with the limits stated in the same report.

## Where to start

Build a labelled set from a public database of known compositions, with generated compositions as the negative class. Train a simple classifier on composition features such as element fractions and their chemical properties. Test on held-out compositions, then on compounds reported after the training cut-off. Show the scores on common and rare element sets separately, since bias often hides there.

## What counts

Meeting the target needs the separation score, the later-compound ranking and the scoring time together. Partial results are a classifier that separates held-out known and generated compositions, and a ranking that keeps most later-reported compounds in the top half.
