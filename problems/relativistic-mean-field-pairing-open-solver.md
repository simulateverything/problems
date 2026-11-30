---
id: relativistic-mean-field-pairing-open-solver
title: Open relativistic mean-field solver with pairing
short: An open, tested solver for nuclei in the relativistic mean-field picture, including pairing between nucleons.
field: nuclear
tags:
- relativistic-mean-field
- pairing
- density-functional
- open-source
- nuclear-structure
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Groups could compare relativistic and non-relativistic functionals on the same footing, using one tested solver.
target:
- metric: Binding energies and charge radii vs. a reference relativistic code, same functional, nuclei with Z = 8 to 82
  goal: ≤ 50 keV and ≤ 0.005 fm
- metric: Wall time for one spherical nucleus with pairing, one laptop CPU
  goal: ≤ 1 min
- metric: 'Test: the code builds from source under an open license and passes its own test suite'
  goal: Pass
compute: 'Small per nucleus: a few iterations on a laptop CPU. Needs a relativistic reference code and a standard functional.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Relativistic mean-field models describe nuclei with the same kind of forces as the nonrelativistic functionals, but in a Dirac framework. They do well for many properties and are widely used. Their solvers are often private, and pairing is treated in several different ways. The result is that results from different groups are hard to compare. The problem asks for an open relativistic mean-field solver with a clear treatment of pairing, that matches a reference code on a standard set of nuclei, and that is documented well enough for others to extend. Speed on a laptop matters, since many studies run thousands of cases.

## Why it matters

Nuclear theorists who work in the relativistic framework would use it as a common base for functional tests. On day one, a user runs the solver for a chosen nucleus and compares the binding energy and radius with a reference.

## The benchmark

Status: **needed**.

Reference values are from an established relativistic code for the same functional and pairing treatment, on a fixed set of nuclei. The benchmark fixes the set before the freeze. A held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final check. The harness reports energy and radius differences, the run time on one laptop CPU, and the test-suite result.

## What exists today

Several relativistic mean-field codes exist and are used for nuclear structure studies. Their pairing treatments differ, and most are not packaged for general use. The solvers agree well when they use the same functional and settings, but the settings are not always reported. An open solver with documented pairing and tests is not standard.

## Where to start

Take one relativistic functional and implement the spherical mean-field solution for a few nuclei with no pairing. Compare with the reference code, and fix any difference in grid or convergence. Add the pairing treatment in one standard form, and check the pairing gap and the binding energy. Extend to deformed nuclei, and write a short test suite for the code. Document the settings so that others can reproduce the results.

## What counts

The target is met when the binding energies and radii agree with the reference on the test set, the spherical runs are quick, and the code builds and passes its tests. Partial credit goes to a correct solver for spherical nuclei without pairing, with the reference agreement documented.
