---
id: phosphorylated-residue-force-field-parameters
title: Force field parameters for phosphorylated and acetylated amino acids
short: A consistent set of simulation parameters for the modified amino acids that cells use as on-off switches, so they can be simulated like ordinary residues.
field: biology
tags:
- force field
- post-translational modification
- phosphorylation
- parameters
- quantum chemistry
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Signalling proteins could be simulated in their switched-on states, which many current models cannot represent correctly.
target:
- metric: Conformer energies vs reference quantum chemistry (CCSD(T)/CBS-quality or DLPNO-CCSD(T) on small models), 200 held-out conformers of modified residues
  goal: MAE ≤ 0.5 kcal/mol
- metric: Backbone φ/ψ distributions vs reference simulations with explicit QM torsion scans, same residues
  goal: KL divergence ≤ 0.1 per residue
- metric: Licence
  goal: OSI-approved, parameters and fitting scripts public
compute: Quantum chemistry for a few hundred small models, plus a few GPU-days of test simulations.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Reads standard parameter files and runs the tests.
- name: OpenFF toolkit
  url: https://github.com/openforcefield/openff-toolkit
  note: Handles the chemistry of modified residues and parameter assignment.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Proteins are often switched on and off by chemical marks, such as a phosphate group added to a serine or an acetyl group added to a lysine. Standard protein force fields handle the ordinary residues well, but parameters for the modified forms are patchy. Many simulations use ad hoc charges that were never checked against quantum chemistry.

The work is detailed rather than deep. Each modified residue needs torsion and charge parameters that agree with quantum references across its conformations, and the set must work with the rest of the protein force field without new problems.

The task is to produce an open, documented parameter set for the common modifications, checked against quantum chemistry and against backbone behaviour in simulation.

## Why it matters

Structural biologists and drug designers who simulate kinases, histone proteins and other signalling proteins that carry these marks. They use it on day one to set up a run with the modified residue in place, rather than replacing it with an unmodified one.

## The benchmark

Status: **needed**.

Use small model compounds for the quantum reference, with conformers generated before the parameters are fitted, and hold out a set of conformers for the test. Compare the parameter energies with the reference energies after the same geometry relaxation. Check backbone angle distributions against reference simulations on a held-out set of peptides, and report results per residue type.

## What exists today

Parameter sets for common phosphorylated residues exist in some force field families, and they have been used for many years. Coverage of acetylated and less common modifications is patchier, and the quality of the fits varies. A documented, checked set that covers the main marks, with fitting scripts, is less common.

## Where to start

Choose the residue set first, and generate conformers for the model compounds with a fixed protocol. Fit the torsions and charges to the quantum energies, holding out a set of conformers. Run short peptide simulations and check backbone distributions for each residue. Publish the fitting scripts with the parameters, so others can refit when a better reference is available.

## What counts

Meeting all targets earns full credit. Partial credit goes to a set that meets the energy target on the held-out conformers for the main phosphorylated residues, even if the backbone target is missed.
