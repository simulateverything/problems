---
id: robust-constrained-hartree-fock-deformed-states
title: Robust search for the lowest deformed mean-field state
short: A solver that reliably finds the lowest-energy shape of a nucleus, instead of getting stuck in a local minimum.
field: nuclear
tags:
- hartree-fock
- deformation
- optimization
- local-minima
- mean-field
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Shape predictions for many nuclei could be trusted without manual checks, which is currently a common cause of error in global studies.
target:
- metric: Fraction of test nuclei where the lowest-energy shape is found, compared with an exhaustive scan on a fine grid
  goal: ≥ 98%
- metric: Mean number of mean-field solutions per nucleus, one 64-core CPU node
  goal: ≤ 30
- metric: Energy of the found state vs. the exhaustive-scan minimum, all test nuclei
  goal: ≤ 20 keV
compute: Tens of mean-field solutions per nucleus, each a few minutes on a CPU node. Needs a mean-field code and an exhaustive reference scan.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many nuclei have shapes that are not spherical. The mean-field energy of a nucleus depends on its shape, and the lowest minimum can be hard to find. Standard solvers often start from a few guessed shapes, and so they can stop in a local minimum that is not the lowest. Global studies that run one solver per nucleus are then wrong for some nuclei in a way that is hard to see. The problem asks for a solver that searches the deformation space in a systematic way, and that finds the lowest state reliably with few solutions per nucleus. Its results should agree with an exhaustive scan on a test set of nuclei.

## Why it matters

Teams running global mean-field calculations use the lowest shape to predict masses and radii. On day one, a user runs the solver on a chart region and gets the lowest shape for each nucleus with a check against the scan.

## The benchmark

Status: **needed**.

Reference values come from an exhaustive scan over the deformation space on a fine grid, for a fixed set of nuclei and one functional. The benchmark fixes the test set before the freeze, and a held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness records whether the lowest state was found, the energy difference from the scan, and the number of solutions, on one 64-core CPU node.

## What exists today

Standard mean-field solvers use constrained calculations on a grid of deformations, or start from a few trial shapes. These work for most nuclei but can miss the lowest state in some cases. Exhaustive scans are reliable but cost many solutions per nucleus. Smarter search methods have been tested in several studies, but there is no open, standard solver that gives a guarantee for a test set.

## Where to start

Take one functional and a set of about fifty nuclei with known scan results. Run the standard solver from a few trial shapes, and count the nuclei where the minimum is missed. Add a search that starts from many shapes on a coarse grid, then refines near the lowest points. Measure the number of solutions per nucleus and the success rate. Tune the search on the training nuclei, and check it on the held-out ones.

## What counts

The target is met when at least 98% of test nuclei reach the scan minimum, the search uses at most 30 solutions per nucleus on average, and the energies agree within 20 keV. Partial credit goes to a search that is correct for a smaller set of nuclei, with the failures listed.
