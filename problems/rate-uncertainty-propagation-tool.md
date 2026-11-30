---
id: rate-uncertainty-propagation-tool
title: Uncertainty propagation for nuclear rates in r-process networks
short: A tool that tests how far uncertain nuclear reaction rates change the final elements in a stellar explosion, and reports which rates matter most.
field: nuclear
tags:
- nucleosynthesis
- uncertainty
- reaction-rates
- r-process
- monte-carlo
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Astrophysicists could see which nuclear measurements would most reduce the uncertainty in predicted gold and platinum yields, and direct experiments toward them.
target:
- metric: Predicted spread of final abundances for 10 benchmark mass regions vs the spread from a full reference Monte Carlo, ratio of widths
  goal: ≥ 0.9 and ≤ 1.1
- metric: Ranking of the 20 most influential rates vs the reference ranking, overlap of the top-20 lists
  goal: ≥ 16 of 20 rates match
- metric: Wall time for 10⁴ network samples of an r-process network, one H100 GPU
  goal: ≤ 4 h
- metric: 'Reproducibility: spread of results across three random seeds for the same inputs'
  goal: ≤ 2 % of the mean
compute: Ten thousand network runs with sampled rates, each a full r-process trajectory. Best run on a GPU with a fast network solver.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many rates in a nucleosynthesis network are not measured. Their values come from models, and the models disagree. Each rate can be sampled from a plausible range, and the network run repeated many times. That shows how the final elements spread. The ask is an open tool that does this sampling for a full r-process network, reports which rates drive the spread, and does it fast enough to run many times for each astrophysical scenario. The tool must match a reference Monte Carlo study where the reference is available, and it must make the sampling choices visible to the user.

## Why it matters

Experimentalists who measure nuclear rates want to know which measurement would reduce the uncertainty most. On day one, a nuclear physics group runs the tool, reads the top rates, and plans a beam experiment around the most influential one.

## The benchmark

Status: **needed**.

The reference is a full Monte Carlo study with a fixed rate set and sampling rule, run with an established open network code on the same scenarios. The author receives the scenarios and the sampling rule, but not the reference widths, which benchmark keepers hold back as a blind set. The harness compares spreads and the top-20 ranking, and times 10⁴ samples on one H100 GPU.

## What exists today

Monte Carlo studies of network uncertainty have been published for r-process conditions, and sensitivity studies pick out influential rates for a few scenarios. Results depend strongly on the sampling choices, and few tools package the workflow so that another group can rerun it for new scenarios.

## Where to start

Take a small r-process network and a single scenario. Sample each rate from a log-normal distribution with a width set by its source. Run 100 samples and check that the spread is stable. Then scale up to 10⁴ samples with a GPU solver. Rank the rates by their correlation with the final abundances. Publish the sampling rule with the code, so that the choice can be changed by a user.

## What counts

Meeting the target means passing all four lines against the blind reference. Partial credit goes to a tool that reproduces the spread for at least five of the ten mass regions and gives a reproducible ranking of the top rates.
