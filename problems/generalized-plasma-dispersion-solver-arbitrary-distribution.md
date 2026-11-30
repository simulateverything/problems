---
id: generalized-plasma-dispersion-solver-arbitrary-distribution
title: Fast dispersion solver for plasma waves in arbitrary velocity distributions
short: A quick solver for the wave modes of a plasma whose particle speeds follow any shape, not just the usual bell curve.
field: plasma
tags:
- dispersion relation
- kinetic
- waves
- distribution function
- gpu
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Wave stability could be checked for measured or simulated distributions directly, instead of for an idealized shape.
target:
- metric: Complex wave frequency vs a reference dispersion solver on 50 benchmark distributions, relative error
  goal: ≤ 0.1 %
- metric: Mode count and root-finding success on the benchmark set, fraction of cases with all unstable roots found
  goal: ≥ 99 %
- metric: Wall time for one dispersion scan over 1000 wave numbers, one H100 GPU
  goal: ≤ 10 s
compute: One GPU for development and timing. Reference roots come from an established CPU solver run on a workstation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A plasma supports waves, and the frequency and growth or damping of each wave depend on the particle speed distribution. For a Maxwellian distribution, the dispersion relation is known in closed form. Real plasmas, and the output of kinetic simulations, often have shapes that are not Maxwellian, with beams, tails or flat regions.

For general distributions, the dispersion relation is an integral equation, and its roots must be found in the complex plane. The roots are close together and can be missed, especially for weakly unstable modes. Standard solvers are accurate but can be slow when scanned over many wave numbers.

The problem asks for a fast solver for the complex roots of the dispersion relation for general distributions, which finds every unstable root and matches a reference solver on held-out distributions.

## Why it matters

Plasma physicists use the wave stability of a distribution to test whether it will hold together. On day one, a team could check a measured or simulated distribution for unstable waves across a range of wave numbers.

## The benchmark

Status: **needed**.

The reference is complex roots from an established dispersion solver on 50 benchmark distributions, including beams and flattened tails. A held-out set of distributions is generated after the solver is frozen. The harness compares the complex frequencies on that set, counts the roots found, and times a full scan on one H100.

## What exists today

Established dispersion solvers exist for general distributions and are used in plasma physics research. They are accurate and well tested, but they run on CPUs. Scans over many wave numbers and distributions are slow, and missed roots in weakly unstable regions are a known pitfall.

## Where to start

Start with a Maxwellian and reproduce its known roots. Then add a beam and check the unstable root. Use a contour or argument-principle method to count the roots before refining them. Test the held-out distributions once the solver is frozen. Report the cases where roots were missed or doubled, and how they were detected.

## What counts

A solver that meets the frequency, root-count and timing targets on the held-out distributions meets the problem. Partial credit goes to a solver that matches the roots for Maxwellian and single-beam cases only, or one that is fast but misses weakly unstable roots.
