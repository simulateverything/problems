---
id: automated-weight-window-generator
title: Automated variance reduction for deep-penetration Monte Carlo shielding
short: A method that sets up the sampling weights in a Monte Carlo shielding run automatically, so that rare deep-penetration particles are counted well.
field: nuclear
tags:
- variance-reduction
- monte-carlo
- shielding
- weight-windows
- radiation
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Shielding teams could get reliable doses behind thick shields without hand-tuning, which is now a slow and error-prone step in many projects.
target:
- metric: Dose at 15 deep detector points vs an analog reference run on fresh shield problems, mean relative error
  goal: ≤ 10 %
- metric: Figure of merit at the deepest detector, ratio to the hand-tuned weight window on the same problem
  goal: ≥ 5 times higher
- metric: Total setup and run time for one shield problem, one 64-core CPU node
  goal: ≤ 6 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A short adjoint or importance estimate, followed by a Monte Carlo run with weights. Hours on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Monte Carlo shielding runs fail in thick shields because almost no particles reach the detector. The result is a noisy and biased answer. Variance reduction methods change the sampling so that more particles are followed where it matters, and weight windows set the right number of particles in each region of space and energy. Setting these windows by hand takes expert time and often misses regions. The ask is an open method that sets the weight windows automatically from an importance estimate, runs the transport with them, and gives reliable doses on fresh shield problems.

## Why it matters

Shielding analysts need reliable dose estimates behind thick shields, where answers from a simple run are unusable. On day one, an analyst runs the method on a shield problem and gets a dose with a stated error for the deepest detector.

## The benchmark

Status: **needed**.

Reference values come from long analog Monte Carlo runs on fresh shield problems, generated after the method is frozen. Benchmark keepers hold back fifteen detector points on a blind set of problems, and the author does not see the reference doses. The harness compares doses and figures of merit on that set, and times the full setup and run on one 64-core CPU node.

## What exists today

Weight window generators exist in several Monte Carlo codes, and they use adjoint or iterative methods. Their settings still need expert choice for each problem, and the results can be biased in regions that the method does not sample well. Automated tools with a test on fresh problems are fewer.

## Where to start

Take a simple slab shield with a point source. Compute an adjoint importance map with a coarse deterministic calculation, and set weight windows from it. Compare the dose with an analog reference. Then extend to a three-dimensional shield, and add the blind problems last.

## What counts

Meeting the target means passing all four lines on the blind problems. Partial credit goes to a method that matches the analog dose within 10 % on the slab problem, with a higher figure of merit than the unbiased run.
