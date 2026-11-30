---
id: faster-coupled-channels-heavy-ion-elastic
title: Faster coupled-channels solver for heavy-ion scattering
short: A faster way to compute how heavy ions scatter off each other when their shapes and excited states are included.
field: nuclear
tags:
- coupled-channels
- heavy-ion
- scattering
- solver
- reaction-theory
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Coupled-channels fits of heavy-ion data could be redone in minutes rather than days, which makes it practical to test models on whole data sets.
target:
- metric: Elastic and inelastic cross sections vs. a converged reference coupled-channels code, same potentials, projectile energies up to a stated limit
  goal: ≤ 1% relative
- metric: Wall time for a 40-channel calculation over 200 angles, one 64-core CPU node
  goal: ≤ 10 min
- metric: 'Test: results match the reference code on the shared benchmark cases, with the same input files'
  goal: Pass
compute: Solving many coupled differential equations for each energy and partial wave. A CPU node is enough. Needs a reference code and the benchmark inputs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When two heavy nuclei collide, they can excite each other's shapes and internal states. Coupled-channels calculations keep track of these excitations by solving a set of coupled equations for every partial wave and energy. Each extra channel adds cost, and the number of channels grows quickly for deformed nuclei. Fits of optical potentials to heavy-ion data therefore run only a few models. The problem asks for a solver that cuts the cost of the coupled equations, while keeping the cross sections within a tight tolerance of a converged reference. The gain should hold for systems with many channels.

## Why it matters

Experimental groups and theorists who analyse heavy-ion data use coupled-channels results to extract nuclear shapes and potentials. On day one, a user runs a set of models for one reaction and compares the predicted angular distributions with a measured data set.

## The benchmark

Status: **needed**.

Reference values come from a converged coupled-channels code on a set of heavy-ion reactions with fixed potentials and channel sets. The benchmark fixes the cases before the freeze. A held-out set of reactions and energies, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the cross-section differences, the run time on one 64-core CPU node, and the agreement on the shared inputs.

## What exists today

Coupled-channels codes are established and widely used for heavy-ion elastic and inelastic scattering. Their algorithms are mostly based on direct integration or matrix methods that scale badly with the number of channels. Faster approaches have been explored, but the mainstream codes are not designed for large channel sets. The result is that fits with many channels are slow and therefore uncommon.

## Where to start

Take one reference case with a small channel set, and reproduce its cross sections with a standard solver. Time each part of the calculation. Introduce a faster integrator or a better choice of the asymptotic matching, and check the change in cross sections. Increase the channel count step by step, and measure how the cost grows. Then test on the held-out cases and compare the timing with the reference code.

## What counts

The target is met when the cross sections agree within 1% on the held-out cases, the 40-channel run fits the time limit, and the shared inputs give matching output. Partial credit goes to a solver that is correct for elastic scattering with a few channels, with the speed-up measured.
