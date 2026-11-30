---
id: nuclear-network-reduction-tool
title: Automatic reduction of large nucleosynthesis networks with error control
short: A tool that shrinks a large reaction network to a smaller one, keeping the abundances of interest correct within a stated error.
field: nuclear
tags:
- reaction-network
- network-reduction
- nucleosynthesis
- error-control
- simulation
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Multi-dimensional simulations could carry accurate nucleosynthesis at a fraction of the cost of the full network, with the error stated for each run.
target:
- metric: Abundances of the target elements, reduced network vs full network on 30 fresh trajectories, maximum relative error
  goal: ≤ 5 %
- metric: Number of isotopes kept in the reduced network, relative to the full network, for the same trajectories
  goal: ≤ 25 % of isotopes
- metric: Wall time per trajectory, reduced network vs full network, one 64-core CPU node
  goal: ≥ 5 times faster
- metric: 'Error estimate: fraction of trajectories where the reported error bound holds, one 64-core CPU node'
  goal: ≥ 95 %
compute: Full network runs on a set of trajectories to train the reduction, then cheap reduced runs. Hours on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Full nucleosynthesis networks have hundreds or thousands of isotopes, and they are the main cost in a multi-dimensional simulation. Many isotopes exist only briefly and do not change the final elements. Removing them can make a network much faster, but only if the error is known. The ask is an open tool that chooses which isotopes and reactions to keep for a class of conditions, computes a bound on the error for each run, and reports when a run falls outside the range where the reduction is valid. The reduction must be tested against the full network on fresh trajectories.

## Why it matters

Simulation groups that model explosions in three dimensions cannot afford the full network for every particle. On day one, a group uses the reduction in its code, and it reports the error bound alongside each result.

## The benchmark

Status: **needed**.

The reference is the full network run on fresh trajectories generated after the reduction is frozen, using an established open network code. The benchmark keepers hold back thirty trajectories as a blind set, and the author does not see their output. The harness compares the target elements, the kept fraction of isotopes, the speed-up and the error bound, using one 64-core CPU node.

## What exists today

Reduced networks are used in several simulation codes, usually with reductions chosen by hand for one class of conditions. Automatic reduction with stated error bounds is less common, and error is often checked only for a few cases.

## Where to start

Choose one condition, such as a range of temperatures and densities typical of a merger ejecta. Run the full network on 100 training trajectories and record which isotopes carry flow. Keep the isotopes that carry most of the flow, and test the reduced network on 30 held-back trajectories. Add an error bound from the largest discarded flow. Expand to more conditions only once the bound holds.

## What counts

Meeting the target means passing all four lines on the blind trajectories. Partial credit goes to a reduction that keeps the target elements within 5 % for one condition with a valid error bound.
