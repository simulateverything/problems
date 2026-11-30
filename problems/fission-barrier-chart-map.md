---
id: fission-barrier-chart-map
title: A map of fission barriers for heavy nuclei from energy functionals
short: A calculation of the energy hill a heavy nucleus must climb to split, computed across the heavy-nuclei region of the chart.
field: nuclear
tags:
- fission
- barriers
- energy-functional
- deformation
- chart
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Reaction and decay studies could use barrier heights for unmeasured heavy nuclei, so that predictions for new isotopes rest on a consistent map.
target:
- metric: Inner and outer barrier heights vs measured barriers for 25 benchmark nuclei, mean absolute error
  goal: ≤ 0.5 MeV
- metric: 'Barrier ordering: fraction of benchmark nucleus pairs where the predicted change in barrier has the correct sign'
  goal: ≥ 90 %
- metric: Wall time for barrier maps of 1000 nuclei, one 64-core CPU node
  goal: ≤ 24 h
- metric: Fraction of nuclei where the path search converges, one 64-core CPU node
  goal: ≥ 98 %
compute: Thousands of constrained mean-field solutions per nucleus, each a few minutes on a CPU core. A full map needs a large CPU node for about a day.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A heavy nucleus can split only after it climbs an energy hill, called the fission barrier. The height and shape of this hill set how long a heavy nucleus lives and which reactions can make it. To compute it, one stretches the nucleus along a path of shapes in a mean-field model, and finds the highest point on the path. Errors are largest for the outer barrier, and for nuclei far from measured ones. The ask is an open tool that finds the path automatically, flags the points where the search fails, and maps barriers across the heavy-nuclei region with a documented convergence rate.

## Why it matters

Fission barriers set how heavy nuclei decay and which reactions can produce them. On day one, a nuclear physicist or data group maps barriers for a list of unmeasured nuclei and uses them to guide model fits or to screen reactions.

## The benchmark

Status: **needed**.

Reference data are measured fission barriers from neutron- and charged-particle-induced reactions on actinides, and from spontaneous fission data, taken from public compilations. Twenty-five nuclei form a blind, held-out set kept by benchmark keepers. The harness compares barrier heights and their ordering on that set. It times the chart-wide run on one 64-core CPU node with a fixed set of inputs.

## What exists today

Constrained mean-field calculations with standard energy functionals give barrier heights for many heavy nuclei. The results are useful but not yet accurate enough for reliable prediction. Errors are largest for the outer barrier and for nuclei far from measured ones. Path searches can fail without warning, and few groups publish maps across the whole heavy region with converged paths.

## Where to start

Use an existing constrained energy-functional code and set up a two-parameter deformation grid for the inner barrier first. Add an automatic path search that follows the lowest-energy route between minima. Then move to the outer barrier with a mass-asymmetric constraint. Batch nuclei across cores. Write a convergence flag for each point, and keep failed paths in the output so they can be checked by hand.

## What counts

Meeting the target means passing all four lines on the held-out nuclei. Partial credit goes to a converged barrier map for the inner barrier with a working convergence flag, even if the outer-barrier line is missed.
