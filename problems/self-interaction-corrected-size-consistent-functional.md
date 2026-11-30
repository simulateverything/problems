---
id: self-interaction-corrected-size-consistent-functional
title: Size-consistent self-interaction correction for molecules
short: A fix for a density functional error that makes energies drift as molecules get larger, so that the corrected energy scales properly with size.
field: chemistry
tags:
- self-interaction error
- size consistency
- density functional theory
- dissociation
- correction
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Dissociation energies and energies of stretched bonds could be computed consistently for molecules of any size, which matters for reaction and materials studies.
target:
- metric: Mean absolute error in dissociation energies of held-out molecules versus CCSD(T) at the complete basis set limit, including stretched bonds
  goal: ≤ 2 kcal/mol
- metric: 'Size-consistency error: energy difference between a molecule and two far-apart copies of its fragments, held-out molecules'
  goal: ≤ 0.5 kcal/mol
- metric: Wall time for one 60-atom molecule single point, one 32-core CPU node
  goal: ≤ 6 h
compute: A few CPU-months to derive the correction and test it on held-out sets. Each reference dissociation curve needs coupled cluster calculations.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with density functional routines where a self-interaction correction can be implemented.
- name: Libxc
  url: https://gitlab.com/libxc/libxc
  note: Library of functionals useful for testing how the correction changes a standard form.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard density functionals contain a small spurious interaction of each electron with itself. This self-interaction error is harmless in many cases but grows when bonds stretch or when a molecule splits into pieces. The result is that dissociation energies are wrong and that energies of molecules do not add up properly when the molecule is pulled apart.

The problem is to design a self-interaction correction that removes this error in a way that is size-consistent, meaning that the energy of two separated fragments equals the sum of their separate energies. It must be accurate for stretched bonds and it must not disturb the accuracy of equilibrium energies.

A consistent correction would make dissociation and bond-breaking studies reliable for molecules of any size.

## Why it matters

Chemists modelling bond breaking, radical formation and catalyst surfaces need energies that behave correctly when molecules separate. On day one, a team could calculate the energy profile of a bond being pulled apart and trust that the curve ends at the right place.

## The benchmark

Status: **needed**.

Reference dissociation energies come from published coupled cluster and multireference calculations for diatomic and small polyatomic molecules, collected before the correction is frozen. A held-out set of molecules is chosen once by the benchmark keepers. The harness reports the dissociation error and the size-consistency test on that set, and times one 60-atom single point on one 32-core CPU node.

## What exists today

Several self-interaction correction schemes exist, and some are size-consistent in limited cases. Others improve stretched bonds but break size consistency or raise the cost sharply. Hybrid functionals reduce the error partly, and the best are still a few kcal/mol off for dissociation of strongly stretched bonds.

## Where to start

Start with diatomic dissociation curves and measure the error of a standard functional and of a simple self-interaction correction. Design the correction so that it is defined per orbital and sums to zero for separated fragments. Test size consistency on two-fragment systems before moving to larger molecules. Keep an eye on the cost, since per-orbital corrections can add many extra steps.

## What counts

A submission meets the target if held-out dissociation errors are at or below 2 kcal/mol, the size-consistency error is at or below 0.5 kcal/mol, and a 60-atom point runs within 6 hours on one 32-core node. Partial credit goes to a size-consistent correction for diatomic molecules and to a clear proof-style check of size consistency on test pairs.
