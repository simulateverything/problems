---
id: quantum-fitted-backbone-torsion-field
title: Protein backbone torsion parameters fitted to quantum chemistry
short: A protein force field whose backbone twist terms are fitted to quantum chemistry on small molecules, so that protein shapes are right without fitting to proteins.
field: biology
tags:
- protein force field
- torsions
- quantum chemistry
- parametrisation
- molecular dynamics
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Protein simulations would rest on energies from physics rather than on years of tuning to the particular proteins used in testing.
target:
- metric: Backbone φ/ψ energy profiles vs reference quantum chemistry on dipeptide models, 40 held-out residue types
  goal: MAE ≤ 0.5 kcal/mol
- metric: Folded-state stability of 20 held-out small proteins, 1 µs simulations, vs experimental structures
  goal: backbone RMSD ≤ 2.0 Å in ≥ 80% of runs
- metric: Wall time per 1 µs of a 100-residue protein in water, one H100 GPU
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, parameters and scripts public
compute: Quantum chemistry for dipeptide models, a few thousand CPU-core-days, plus a few thousand GPU-hours for validation simulations.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Runs the validation simulations and reads the parameter format.
- name: AmberTools
  url: https://ambermd.org
  note: A long-standing source of protein force field parameter sets for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A protein force field gives the energy of every atom position in a protein. The backbone twist terms set the shape of the chain, and they are among the hardest parts to get right. Many current fields tune these terms against a mix of quantum results and folded-protein data, which can make tests on those same proteins look better than they are.

The challenge is to fit the twist terms to quantum chemistry on small models only, and then show that the whole protein stays folded in simulation. The energy surfaces of small models are not the same as those of a full protein, and errors can compound.

The task is to build an open protein force field whose backbone terms come from quantum references, and that keeps small proteins folded in simulation on held-out test proteins.

## Why it matters

Computational biologists and drug designers who need protein simulations that they can trust without relying on a specific set of benchmark proteins. They use it on day one for a new protein, starting from the parameters rather than a tuned set.

## The benchmark

Status: **needed**.

Use dipeptide models for the quantum reference, with conformers fixed before fitting and a held-out set of residue types. Test the held-out small proteins against experimental structures with 1 µs simulations, each started from the experimental fold. Report the energy error, the folded-state fraction and the backbone RMSD. Time one 100-residue protein on one H100.

## What exists today

Modern protein force fields are accurate for many proteins, but their parameters were tuned using experimental and simulation data on common test proteins. Fields fitted more directly to quantum data exist, and they show some differences in folding behaviour. The best fields still show errors on some folds, and a quantum-only fit that matches the best fields on held-out proteins is not established.

## Where to start

Generate dipeptide conformers and compute quantum energies with a fixed protocol. Fit the backbone torsions to the quantum profiles and keep all other terms from a standard field. Test small folded proteins that were excluded from fitting, starting from the experimental fold. Compare the results against an existing field on the same test set, so the comparison is honest.

## What counts

Meeting all targets earns full credit. Partial credit goes to a field that meets the energy target on held-out residue types, even if the folded-state target is missed.
