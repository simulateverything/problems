---
id: lattice-quasi-pdf-matching
title: Lattice matching from quasi-distributions to light-cone PDFs
short: A matching method that converts lattice quasi-distributions into the light-cone parton distributions that collider predictions use.
field: particle
tags:
- quasi-pdf
- lattice-qcd
- matching
- parton-distributions
- perturbative-qcd
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Lattice calculations could supply the shape of the proton's quark distributions at fixed momentum, which would constrain global fits in regions where data are sparse.
target:
- metric: Matched quark distribution at a stated scale against a global fit at the same scale, for momentum fractions 0.1 to 0.5, mean absolute difference
  goal: ≤ 0.05 in units of x·f(x)
- metric: Residual dependence on the matching scale, relative change over the stated range
  goal: ≤ 3%
- metric: Wall time to match one quasi-distribution on one 64-core CPU node
  goal: ≤ 30 min
compute: 'The matching step is cheap. The expensive part is the lattice input: large-momentum quasi-distributions on fine ensembles.'
starting_points:
- name: LHAPDF
  url: https://lhapdf.hepforge.org
  note: Standard library for comparing the matched result with global PDF sets.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Parton distributions are defined through light-cone correlators, which are not directly accessible on a Euclidean lattice. A way around this is to compute quasi-distributions, which use spatial separations, and then match them to the light-cone result using a perturbative relation. The matching works at large hadron momentum, and the lattice numbers have to be extrapolated in that momentum.

The matching kernel has been computed at one loop, and higher-order terms are needed for precision. The lattice data also carry discretization and finite-volume effects, and the result depends on how these are treated.

The ask is a matching tool that takes a quasi-distribution on a lattice ensemble and returns the light-cone distribution at a stated scale, with a residual scale dependence within the stated limit and an agreement with global fits in the overlap region.

## Why it matters

Global PDF fits have poor constraints at some momentum fractions and for some flavours. Lattice-based shapes could give an independent input, and groups that study hadron structure use them to test fits.

## The benchmark

Status: **needed**.

The reference is a global PDF fit at the same scale, used only as a comparison in the overlap region. The held-out part is a set of quasi-distributions on a new ensemble generated after the tool is frozen, with momentum values chosen in advance. The harness compares the matched distributions with the global fit, tests the scale dependence, and records the wall time. Reference hardware is one 64-core CPU node.

## What exists today

Quasi-PDF and pseudo-PDF approaches are established, with one-loop matching available and higher-order work underway. Lattice calculations of the valence quark shape have been published at several momenta. The matching is sensitive to the choice of kernel and to the extrapolation in momentum, and the uncertainties are large in parts of the range.

## Where to start

Begin with the one-loop matching on a published quasi-distribution, and reproduce the published light-cone result. Add the finite-volume and discretization corrections with a stated rule. Test the scale dependence, and compare with a global fit at the same scale. Then apply the procedure to a new ensemble with a different lattice spacing.

## What counts

The tool meets the target when the matched result agrees with the global fit in the stated range and passes the scale-dependence test on the held-out ensemble. Partial credit goes to a reproduced one-loop matching with a documented extrapolation, and to a correct scale-dependence test.
