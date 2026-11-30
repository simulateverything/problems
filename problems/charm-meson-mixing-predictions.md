---
id: charm-meson-mixing-predictions
title: Fast predictions for D-meson mixing and charm CP violation
short: Charm mesons turn into their own antiparticles at a very slow rate, and this tool predicts that rate quickly, including its sensitivity to new particles.
field: particle
tags:
- charm mixing
- d mesons
- cp violation
- flavour physics
- long distance
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Charm mixing data could constrain a new-physics model in a scan as easily as kaon and B mixing already do.
target:
- metric: Agreement of the predicted mixing parameters x and y with the published reference fit for the reference inputs, measured as the relative difference
  goal: ≤ 5 %
- metric: Agreement of the predicted CP-violating asymmetry with a reference calculation on 10³ fresh input sets, measured as the mean difference in units of the stated uncertainty
  goal: ≤ 0.2σ
- metric: Wall time for one prediction with uncertainties, one 64-core CPU node
  goal: ≤ 1 min
compute: A workstation and the published inputs and reference fits. An attempt is a few months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Charm mesons are made of a charm quark and a lighter antiquark. Like neutral kaons and B mesons, they can turn into their own antiparticles and back. This mixing is very slow for charm, and the Standard Model predicts it at a small level that is hard to calculate. The main difficulty is the long-distance strong interaction, which mixes many intermediate states and cannot be computed from first principles in a simple way.

Mixing is described by two numbers, x and y, and a small CP-violating phase. Their measured values combine many decay channels, and the theory prediction depends on hadronic effects with uncertainties that are hard to estimate. Model builders would like to test new particles against these numbers, but the uncertainties often exceed the size of the new-physics effect.

The task is to build a tool that predicts the mixing parameters and the CP-violating asymmetry with their uncertainties, and that agrees with a reference calculation on fresh input sets.

## Why it matters

Charm physicists and model builders use these predictions to test new particles against mixing measurements. On day one, a group could enter a model's parameters and compare the predicted mixing with the published fit.

## The benchmark

Status: **needed**.

The reference is the published charm mixing fit for the reference inputs, and a reference calculation of the CP-violating asymmetry. Fresh input sets are drawn after the tool is frozen. The harness reports the mixing parameters against the published fit, and the asymmetry against the reference calculation.

Timing is measured on one 64-core CPU node for one prediction with uncertainties.

## What exists today

Published charm mixing fits are made by expert groups, and the long-distance contributions are estimated with different methods that disagree at the level that matters for new-physics tests. Public tools that give these predictions with checked uncertainties are limited. A tool that is fast, consistent and checked on fresh inputs is not yet established.

## Where to start

Reproduce the published mixing parameters for the reference inputs, and identify the terms that depend on long-distance effects. Build a reference calculation for the CP-violating asymmetry on a few input sets, and compare it with the tool. Estimate the uncertainty of the long-distance terms with a stated method, and check the coverage on fresh inputs. Time one prediction.

## What counts

A solution meets the target if its mixing parameters agree with the published fit within 5 %, its asymmetry agrees with the reference within 0.2σ, and it meets the timing goal. Partial credit is given for a tool that reproduces the published mixing parameters, with the asymmetry comparison reported.
