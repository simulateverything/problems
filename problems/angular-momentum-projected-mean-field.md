---
id: angular-momentum-projected-mean-field
title: Angular-momentum projection for mean-field nuclear states
short: An open code that restores the correct spin and parity of mean-field nuclear states, so that their energies can be compared with experiment.
field: nuclear
tags:
- angular-momentum-projection
- mean-field
- spectroscopy
- deformed-nuclei
- symmetry-restoration
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Mean-field models could give excitation spectra with the right spins for deformed nuclei, which is what spectroscopy experiments measure.
target:
- metric: Projected excitation energies vs. measured levels, nuclei with A = 20 to 60, same functional
  goal: ≤ 300 keV mean error
- metric: Wall time for projection of one deformed nucleus onto spins 0 to 20, one 64-core CPU node
  goal: ≤ 2 hours
- metric: 'Test: projected norms and energies agree with a reference projection code for three nuclei'
  goal: Pass
compute: Many overlap integrals over rotation angles for each deformed state. Needs a mean-field code that gives wavefunctions and a set of measured levels.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Mean-field states are not eigenstates of angular momentum. A deformed nucleus in a mean-field calculation has a shape that breaks rotational symmetry, so its energy is not directly a spectrum. Projection onto a definite spin fixes this, but it needs integrals over rotation angles for every state, which is costly. Several codes do projection for a few nuclei, usually with hand-tuned choices. The problem asks for an open projection code that works on the output of standard mean-field solvers, produces spectra for many spins and nuclei, and matches a reference projection code. Its results should reproduce measured low-lying levels in a set of deformed nuclei.

## Why it matters

Spectroscopy theorists would use projected spectra to interpret measured levels and to choose which states to study. On day one, a user projects a deformed state and compares the predicted spin sequence with the measured one.

## The benchmark

Status: **needed**.

Reference values are measured excitation energies and spins of low-lying states in deformed nuclei, and projected energies from an established code for three nuclei. The benchmark fixes the nuclei and functional before the freeze. A held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports energy errors against the levels, spin assignments, and run time on one 64-core CPU node.

## What exists today

Projected mean-field calculations exist for many deformed nuclei, and they often reproduce the low-lying spin sequences. Each research group usually has its own code, and the choice of basis and of the number of angle points is made by hand. Open tools that take standard mean-field output and project it for a wide range of nuclei are rare, and their results are hard to compare across groups.

## Where to start

Take the mean-field wavefunctions for one deformed nucleus from a standard solver, and compute the overlap on a grid of rotation angles. Project onto spin 0 and spin 2, and check that the norms are stable against grid size. Compare the energies with the measured levels. Extend to a full range of spins, and time each step. Then repeat for a second nucleus, and document the choices you made.

## What counts

The target is met when the projected energies are within 300 keV on average for the held-out nuclei, the spin range runs within the time limit, and the reference checks pass. Partial credit goes to correct projections for one nucleus, or to a code that matches the reference norms on the test set.
