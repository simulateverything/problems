---
id: superheavy-fusion-fission-dynamics-code
title: A fusion and fission dynamics code for superheavy element synthesis
short: A simulation of two heavy nuclei merging, then either fusing or splitting apart, to predict how often a new superheavy element forms.
field: nuclear
tags:
- fusion-fission
- superheavy
- dynamics
- cross-sections
- langevin
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could choose reactions and beam energies with a predicted yield before a long beam run, instead of relying on trial runs.
target:
- metric: Evaporation residue cross sections vs measured values for 12 benchmark reactions, agreement factor
  goal: within a factor of 2
- metric: Quasi-fission fraction vs measured mass-angle distributions for 6 benchmark reactions, mean absolute error
  goal: ≤ 10 percentage points
- metric: Wall time for a full excitation-energy scan of one reaction, one 64-core CPU node
  goal: ≤ 6 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Langevin trajectories from contact through the fusion barrier, over many impact parameters and energies. Several hours of CPU time per reaction on a large node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

To make a superheavy element, two heavy nuclei must touch and stay together long enough to form one compound nucleus. That compound nucleus is very likely to split apart again. Only a small fraction survives after it sheds its excitation energy by emitting neutrons. Predicting this fraction means modelling the capture, the fast splitting called quasi-fission, the slower fission, and the evaporation of neutrons. The ask is an open code that links these stages, reproduces measured cross sections for known reactions, and reports the uncertainty that comes from its fitted parameters. It should be fast enough to scan beam energies for a new reaction.

## Why it matters

Groups that run superheavy element experiments need to choose beams and energies before expensive runs. On day one, a user enters a planned reaction and gets a predicted survival yield with a range, to decide whether the beam time is worth it.

## The benchmark

Status: **needed**.

Reference data are measured evaporation residue cross sections and mass-angle distributions for heavy-ion reactions in the heavy and superheavy region, taken from published campaigns. Twelve reactions form a blind, held-out set kept by benchmark keepers. The harness compares cross sections and quasi-fission fractions on that set. It times one reaction scan on 64 CPU cores.

## What exists today

Dynamical models that join capture, quasi-fission and fission with evaporation codes exist, and they reproduce trends for well-studied reactions. Predictions for new reactions carry large uncertainties. Several model parameters are fitted to the same data, and few of the codes are open, versioned tools with uncertainty bands.

## Where to start

Start with a one-dimensional capture model using a standard fusion barrier distribution. Add a Langevin fission channel with a fixed friction coefficient. Couple the output to a statistical evaporation code for the residues. Fit parameters on six reactions and test on the other six, not the reverse. Report uncertainty from sampling the parameters. Save the output of each stage so that failures can be traced.

## What counts

Meeting the target means passing all four lines on the held-out reactions. Partial credit goes to a code that reproduces the residue cross sections within a factor of 2 on the held-out set, even if the quasi-fission line is missed.
