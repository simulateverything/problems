---
id: gw-dmft-oxide-band-gap-predictor
title: A GW+DMFT workflow for band gaps in correlated oxides
short: An open workflow that predicts the band gap of transition-metal oxides by combining GW and DMFT, checked against photoemission data.
field: quantum-matter
tags:
- gw-dmft
- band-gap
- transition-metal-oxides
- photoemission
- workflow
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Materials researchers could screen oxides for electronic gaps before synthesis, with a method that accounts for strong correlation.
target:
- metric: Band gap error against photoemission and inverse-photoemission gaps, held-out set of 10 correlated oxides, mean absolute error
  goal: ≤ 0.2 eV
- metric: Largest band gap error on the same set
  goal: ≤ 0.5 eV
- metric: Wall time for one compound with 3 correlated d-orbitals, one 64-core CPU node
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Hundreds of CPU-hours per compound on a modern node. Screening a large set needs a cluster.
starting_points:
- name: TRIQS
  url: https://github.com/TRIQS/triqs
  note: Open many-body toolkit with DMFT tools that a GW+DMFT workflow can build on.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open density functional code that provides the starting electronic structure.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A band gap is the energy needed to free an electron in an insulator. Standard density functional theory often gets gaps too small, and it fails badly for oxides whose electrons repel strongly. GW is a better method for the band structure, and DMFT is better for strong local correlation. Combining them, as GW+DMFT does, is the right physics, but it is hard to run.

The two steps need to share data, such as a basis of localised orbitals and a self-energy that both sides agree on. Small mismatches can shift the gap by a large amount. Few open codes run the full loop on real compounds.

The task is to build an open GW+DMFT workflow that takes a crystal structure and predicts a band gap for correlated oxides. It must be automated enough to run on a list of compounds without hand tuning.

## Why it matters

Materials chemists and device researchers screening oxides would use it on day one to rank candidate insulators and semiconductors before spending time on synthesis or detailed experiments.

## The benchmark

Status: **needed**.

The reference data is the experimental gap from combined photoemission and inverse-photoemission measurements, taken from the published literature for a set of oxides. The benchmark keepers hold out 10 compounds that are not used during development. The reference hardware is one 64-core CPU node. The harness reports the mean and largest errors and the run time per compound.

## What exists today

GW calculations for simple semiconductors are routine in open codes. GW+DMFT has been applied to a number of correlated oxides, but mainly in specialist research codes. The loop is slow, and results for new compounds often need manual tuning, so a general open workflow is not yet available.

## Where to start

Start with a single well-studied oxide and reproduce its published gap in a DFT-plus-DMFT calculation. Then add the GW self-energy step and check that the basis of localised orbitals is the same in both parts. Automate the input for each compound, and fix the convergence settings on a training set before running the held-out set.

## What counts

Meets the target if the mean error and largest error hold on the held-out set and the time line is met. Partial credit goes to a workflow that reproduces the gap of one oxide within 0.2 eV and to a working automated pipeline with a documented failure list.
