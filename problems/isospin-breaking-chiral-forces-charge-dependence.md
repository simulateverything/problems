---
id: isospin-breaking-chiral-forces-charge-dependence
title: Isospin-breaking chiral forces for charge-dependent nuclei
short: Nuclear forces that include the small differences between protons and neutrons, so that nuclei with unequal numbers of each are described correctly.
field: nuclear
tags:
- isospin-breaking
- chiral-eft
- charge-dependence
- nuclear-forces
- coulomb
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Mirror nuclei and the energies of neutron-rich nuclei could be predicted with the small charge effects included, which matters for tests of the forces.
target:
- metric: Proton-proton and neutron-proton scattering lengths vs. measured values, same interaction
  goal: ≤ 1% relative
- metric: Mirror-nucleus binding energy difference vs. measured values, A = 3 to 16
  goal: ≤ 0.2 MeV
- metric: Wall time for an A = 16 calculation with isospin breaking, one 64-core CPU node
  goal: ≤ 24 hours
compute: Repeated few-body and many-body runs with fitted constants, on a CPU node. Needs a chiral interaction and a reference data set for the charge-dependent terms.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nuclear forces are close to the same for protons and neutrons, but not exactly. The electric charge of the proton and small differences in quark masses make the forces slightly different. These differences are small, yet they matter for the energies of mirror nuclei and for some fine details of nuclear structure. Chiral effective field theory can include them in a systematic way, but the extra constants must be fitted and the many-body calculations must carry them correctly. The problem asks for a set of isospin-breaking chiral forces, fitted to few-body and scattering data, that predicts mirror-nucleus energy differences and the scattering lengths within stated errors. The forces should work in an existing many-body solver.

## Why it matters

Nuclear structure groups would use the forces to test whether the mirror energy differences and the charge dependence are understood. On day one, a user computes the energy difference of a mirror pair and compares it with a measured value.

## The benchmark

Status: **needed**.

Reference data are measured scattering lengths, the binding energies of few-nucleon systems, and the measured energy differences of mirror nuclei. The benchmark fixes the training set and the nuclei before the freeze. A held-out set of mirror pairs, chosen by the benchmark keepers after the freeze, is used for the final test. The harness reports the scattering-length and mirror-pair errors and the run time on one 64-core CPU node.

## What exists today

Isospin-breaking terms have been added to chiral two-nucleon forces by several groups, and they explain much of the mirror energy difference in light nuclei. Coulomb interactions are typically treated well, but the strong isospin-breaking part is less settled. The many-body calculations that include it are costly, and most published work covers only the lightest nuclei. A complete, open, fitted set for medium nuclei does not yet exist.

## Where to start

Start with the two-nucleon forces and add the charge-dependent terms with their known structures. Fit the constants to the scattering lengths, then check the mirror pairs for mass numbers 3 to 7. Include the Coulomb interaction explicitly, and separate its contribution from the strong isospin-breaking part. Then extend to a many-body solver for nuclei up to A = 16, and track the cost. Publish the fitted constants with their uncertainties.

## What counts

The target is met when the scattering lengths are within 1%, the mirror differences are within 0.2 MeV for the held-out pairs, and the A = 16 run fits the time limit. Partial credit goes to a correct fit for the few-nucleon systems, or to the scattering lengths alone.
