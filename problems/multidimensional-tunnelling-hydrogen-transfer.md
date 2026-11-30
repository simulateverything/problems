---
id: multidimensional-tunnelling-hydrogen-transfer
title: Multidimensional tunnelling corrections for hydrogen transfer
short: A method that corrects reaction rates for atoms passing through energy barriers instead of over them, using the full shape of the barrier.
field: chemistry
tags:
- tunnelling
- rate constants
- hydrogen transfer
- transition state theory
- kinetics
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Rate constants for hydrogen-transfer steps, which are often dominated by tunnelling at low temperatures, could be predicted without a separate fit for each reaction.
target:
- metric: Mean absolute error in log10 of rate constants at 300 K and 500 K versus experimental rate data for held-out hydrogen-transfer reactions
  goal: ≤ 0.3 log10 units
- metric: Mean absolute error in the tunnelling factor at 300 K versus a converged multidimensional reference on held-out barriers
  goal: ≤ 20%
- metric: Wall time for one tunnelling correction on a 12-atom reaction, one 8-core CPU node, given the potential energy surface
  goal: ≤ 10 min
compute: A few CPU-weeks to implement and test the correction against reference rate data. Reference potential energy surfaces are the main cost.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with structure and path tools that a tunnelling calculation can use.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an atom such as hydrogen crosses an energy barrier, quantum mechanics lets it pass through the barrier as well as over it. At low temperatures, and for light atoms, this tunnelling can speed up a reaction by a large factor. Simple corrections treat the barrier as a one-dimensional hill, which often misses the true shape and can be wrong by a factor of several.

The problem is to build a tunnelling correction that uses the full multidimensional shape of the barrier, while staying cheap enough to apply to many reactions. It must reproduce converged reference tunnelling factors and must give rate constants that agree with experimental data for held-out hydrogen-transfer reactions.

A dependable correction would let kinetics modellers include tunnelling in every hydrogen-transfer step of a mechanism.

## Why it matters

Combustion and atmospheric modellers use rate constants for hydrogen transfer in almost every mechanism. On day one, a modeller could correct the rate constants in a mechanism for low-temperature ignition and see how much the predicted ignition delay changes.

## The benchmark

Status: **needed**.

Reference rate constants come from published experimental measurements for hydrogen-transfer reactions, and reference tunnelling factors come from converged multidimensional calculations, both collected before the correction is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of tuning. The harness reports the rate and tunnelling errors on that set and times one correction on one 8-core node.

## What exists today

Several tunnelling corrections are used in kinetics studies, from simple one-dimensional forms to more detailed multidimensional treatments. The detailed forms are accurate for simple reactions but costly, and simple forms can be off by a large factor at low temperature. Experimental rate data for hydrogen transfer are limited at the lowest temperatures.

## Where to start

Begin with a small set of hydrogen-transfer reactions that have experimental rates and converged tunnelling factors. Implement a one-dimensional correction and measure its error at low temperature. Add a multidimensional treatment along the minimum energy path and compare. Choose the simplest form that meets the target on the training split, then test on held-out reactions.

## What counts

A submission meets the target if held-out rate constants are within 0.3 log10 units at 300 and 500 K, tunnelling factors are within 20% of the converged reference, and a correction runs in 10 minutes on one 8-core node. Partial credit goes to a correction that works for one reaction family and to a validated tunnelling factor on a set of held-out barriers.
